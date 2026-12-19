#!/usr/bin/env python3
"""
hours_per_worker.py -- the hours table with the yearly hours a worker of the
national accounts (EXIOBASE 3, 2022, and Penn World Table 11.0).

The hours table counts a worker's usual weekly hours for 52 weeks. Paid leave
and public holidays are not taken out. For each of the 44 countries the table
has by name:

    factor = (hours a worker a year, national accounts)
             / (the table's hours / the table's people employed)

The hours of every industry of the country are multiplied by the factor. The
five "rest of" regions keep the table's hours. Then the hours behind final
purchases are solved again: m' = e' (I-A)^-1.

Writes world_hours_pwt_result.json, with the keys that hours_by_buyer.py reads.

Run:  python hours_per_worker.py          # parse EXIOBASE (~4 min), write the file
      python hours_per_worker.py --show   # print the file
      python hours_per_worker.py --test   # the declared checks L0 to L4
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
OUT = os.path.join(HERE, "world_hours_pwt_result.json")

# Hours a worker a year, 2022. Penn World Table 11.0, read on
# https://ourworldindata.org/grapher/annual-working-hours-per-worker?tab=table&time=2022
# on 2026-12-18. Keys are the region codes of EXIOBASE.
PWT = {
    "AT": 1437, "BE": 1590, "BG": 1619, "CY": 1836, "CZ": 1779, "DE": 1340, "DK": 1385, "EE": 1602,
    "ES": 1653, "FI": 1513, "FR": 1492, "GR": 1882, "HR": 1963, "HU": 1698, "IE": 1683, "IT": 1691,
    "LT": 1625, "LU": 1459, "LV": 1630, "MT": 1847, "NL": 1443, "PL": 1818, "PT": 1720, "RO": 1802,
    "SE": 1436, "SI": 1610, "SK": 1610, "GB": 1529, "US": 1790, "JP": 1652, "CN": 2339, "CA": 1724,
    "KR": 1881, "BR": 2000, "IN": 2430, "MX": 1640, "RU": 2080, "AU": 1588, "CH": 1536, "TR": 1759,
    "TW": 2034, "NO": 1422, "ID": 1956, "ZA": 2184,
}


def compute() -> dict:
    import pymrio
    print("parsing EXIOBASE 3 (~2 min)...")
    exio = pymrio.parse_exiobase3(path=ZIP)
    x = exio.x["indout"].values.astype(np.float64)
    idx = exio.Z.index
    Z = exio.Z.values.astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        inv_x = np.where(x > 0, 1.0 / x, 0.0)
    A = Z * inv_x[np.newaxis, :]
    del Z

    Fe = exio.employment.F
    unit = exio.employment.unit
    rows_table = []
    for s in Fe.index:
        u = str(unit.loc[s].values[0]) if s in unit.index else "?"
        rows_table.append(dict(row=str(s), unit=u, world=float(Fe.loc[s].sum())))
    hour_rows = [s for s in Fe.index if str(s).startswith("Employment hours")]
    # people: every "Employment" row that is not an hours row and not a sub-group row
    people_rows = [s for s in Fe.index if str(s).startswith("Employment")
                   and not str(s).startswith("Employment hours") and "ulnerable" not in str(s)]
    hrs = Fe.loc[hour_rows].sum(axis=0).values.astype(np.float64)        # M.hr
    ppl = Fe.loc[people_rows].sum(axis=0).values.astype(np.float64)      # 1000 p

    n = A.shape[0]
    regions = [r for r, _ in idx]
    region_list = list(dict.fromkeys(regions))
    n_prod = n // len(region_list)
    names = [str(s) for _, s in idx[:n_prod]]
    pnum = np.array([i % n_prod for i in range(n)])
    rnum = np.array([region_list.index(r) for r in regions])

    hrs_r = np.zeros(len(region_list))
    ppl_r = np.zeros(len(region_list))
    np.add.at(hrs_r, rnum, hrs)
    np.add.at(ppl_r, rnum, ppl)
    factor = np.ones(len(region_list))
    table = {}
    for k, r in enumerate(region_list):
        own = hrs_r[k] * 1e6 / (ppl_r[k] * 1e3) if ppl_r[k] > 0 else 0.0
        if r in PWT and own > 0:
            factor[k] = PWT[r] / own
        table[r] = dict(people_million=ppl_r[k] / 1e3, hours_billion=hrs_r[k] / 1e3,
                        hours_a_worker_table=own, hours_a_worker_pwt=PWT.get(r),
                        factor=float(factor[k]), hours_billion_corrected=hrs_r[k] * factor[k] / 1e3)
    hrs2 = hrs * factor[rnum]

    with np.errstate(divide="ignore", invalid="ignore"):
        e1 = np.where(x > 0, hrs / x, 0.0)
        e2 = np.where(x > 0, hrs2 / x, 0.0)
    lost2 = float(hrs2[x <= 0].sum())

    Y = exio.Y
    Yreg = np.zeros((n, len(region_list)))
    for j, r in enumerate(region_list):
        cols = [col for col in Y.columns if str(col[0]) == r]
        Yreg[:, j] = Y[cols].sum(axis=1).values.astype(np.float64)

    M = np.eye(n) - A
    del A
    print("solving (I-A)^T m = e, for the table's hours and the corrected hours ...")
    m = np.linalg.solve(M.T, np.column_stack([e1, e2]))
    print("solving (I-A) X = Y, by buying region ...")
    X = np.linalg.solve(M, Yreg)                       # output needed anywhere, for each buying region
    del M

    def by_buyer(mv):
        out = {}
        for j, r in enumerate(region_list):
            hb = np.zeros(n_prod)
            np.add.at(hb, pnum, mv * Yreg[:, j])
            out[r] = [round(float(v), 3) for v in hb]
        return out

    eur_by_buyer = {}
    for j, r in enumerate(region_list):
        eb = np.zeros(n_prod)
        np.add.at(eb, pnum, Yreg[:, j])
        eur_by_buyer[r] = [round(float(v), 3) for v in eb]

    def by_region(h):
        out = {}
        for k, r in enumerate(region_list):
            sel = rnum == k
            w = np.zeros(n_prod)
            np.add.at(w, pnum[sel], h[sel])
            out[r] = [round(float(v), 3) for v in w]
        return out

    def who_for_whom(ev):
        # hours worked in region r (rows) for the final buyers of region b (columns)
        H = np.zeros((len(region_list), len(region_list)))
        np.add.at(H, rnum, ev[:, np.newaxis] * X)
        return [[round(float(v), 3) for v in row] for row in H]

    worked2 = np.zeros(n_prod)
    np.add.at(worked2, pnum, hrs2)
    out = dict(
        unit="million hours a year; final demand in million EUR; people in millions",
        year=2022,
        products=names,
        region_list=region_list,
        employment_rows=rows_table,
        hour_rows=[str(s) for s in hour_rows],
        people_rows=[str(s) for s in people_rows],
        by_region=table,
        worked=[float(v) for v in worked2],
        worked_by_region=by_region(hrs2),
        bought_by_buyer_region=by_buyer(m[:, 1]),
        bought_by_buyer_region_table=by_buyer(m[:, 0]),
        final_demand_eur_by_buyer_region=eur_by_buyer,
        worked_in_row_for_buyers_in_column=who_for_whom(e2),
        worked_in_row_for_buyers_in_column_table=who_for_whom(e1),
        hours_in_cells_without_output=lost2,
    )
    json.dump(out, open(OUT, "w"), indent=0)
    return out


def load() -> dict:
    return json.load(open(OUT))


def show(o):
    print("EMPLOYMENT ROWS OF THE TABLE (world sums)")
    for r in o["employment_rows"]:
        print(f"  {r['row']:<50}{r['unit']:>8}{r['world']:16.1f}")
    print("hours rows added:", o["hour_rows"])
    print("people rows added:", o["people_rows"])
    t = o["by_region"]
    print(f"\n{'region':<8}{'people M':>10}{'hours bn':>10}{'h/worker':>10}{'PWT':>8}{'factor':>8}{'corrected bn':>14}")
    for r, v in t.items():
        pw = f"{v['hours_a_worker_pwt']:8.0f}" if v["hours_a_worker_pwt"] else "       -"
        print(f"{r:<8}{v['people_million']:10.1f}{v['hours_billion']:10.1f}{v['hours_a_worker_table']:10.0f}"
              f"{pw}{v['factor']:8.2f}{v['hours_billion_corrected']:14.1f}")
    ppl = sum(v["people_million"] for v in t.values())
    h1 = sum(v["hours_billion"] for v in t.values())
    h2 = sum(v["hours_billion_corrected"] for v in t.values())
    print(f"{'WORLD':<8}{ppl:10.1f}{h1:10.1f}{h1 * 1e3 / ppl:10.0f}{'':8}{h2 / h1:8.2f}{h2:14.1f}")
    named = [r for r in t if t[r]["hours_a_worker_pwt"]]
    a = sum(t[r]["hours_billion"] for r in named)
    b = sum(t[r]["hours_billion_corrected"] for r in named)
    print(f"44 named countries: {a:.1f} -> {b:.1f} billion hours ({100 * (b / a - 1):+.1f}%)")
    print(f"5 'rest of' regions, unchanged: {h1 - a:.1f} billion hours")


def test(o):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    sub = [r for r in o["hour_rows"] if "ulnerable" in r or "total" in r.lower()]
    chk("L0", not sub, f"{len(o['hour_rows'])} hours rows added; rows for a sub-group among them: {sub or 'none'}")
    w = sum(o["worked"]) - o["hours_in_cells_without_output"]
    b = sum(sum(v) for v in o["bought_by_buyer_region"].values())
    chk("L1", abs(b - w) / w <= 0.001, f"bought {b / 1e3:.1f} against worked {w / 1e3:.1f} billion")
    t = o["by_region"]
    ppl = sum(v["people_million"] for v in t.values())
    chk("L2", 3100 <= ppl <= 3800, f"{ppl:.0f} million people employed in the table")
    de = t["DE"]["hours_billion_corrected"]
    chk("L3", 52 <= de <= 63, f"Germany {de:.1f} billion hours")
    tot = sum(o["worked"]) / 1e3
    chk("L4", 6860 <= tot <= 7625, f"world {tot:.0f} billion hours")
    return bad


if __name__ == "__main__":
    o = load() if ("--show" in sys.argv or "--test" in sys.argv) else compute()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
