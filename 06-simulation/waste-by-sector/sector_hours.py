#!/usr/bin/env python3
"""
sector_hours.py -- the hours behind US consumption, by the sectors that the
waste rows of 02-research/Data_sector-waste.md name.

Request sr-20261120-waste-by-sector-and-the-plausible-range-of-r.

TWO READINGS, per US person per year (EXIOBASE 3, 2022, pxp)
  BOUGHT   hours behind the products that final consumers buy, anywhere on
           Earth (households + non-profits + government). Retail and wholesale
           hours are shared out to goods by spending on goods. This is the
           method of essentials-basket/essentials.py, and the totals must agree.
  WORKED   hours worked IN a group of sectors, anywhere on Earth, behind the
           same consumption, however the accounts file them. This is the
           method of essentials-basket/logistics_chain.py.

Run:  python sector_hours.py            # parse EXIOBASE (~3 min), write the cache
      python sector_hours.py --show     # print the cache
      python sector_hours.py --test
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
CACHE = os.path.join(HERE, "sector_hours_result.json")
ESSENTIALS = os.path.join(SIM, "essentials-basket", "essentials_result.json")
FC = "Final consumption expenditure"
US_POP_M = 333.3

R = lambda a, b: list(range(a, b + 1))
TRADE = [154, 155]
GOODS = set(R(1, 149))

# BOUGHT: product numbers, 1-based. The first two rows are essentials.py's own.
FIXED = {
    "Food eaten at home":    R(1, 14) + [19] + R(43, 53),
    "Clothing and footwear": [55, 56, 57],
    "Shelter services":      [168],
    "Health and social care": [175],
}
# Rows picked by NAME, so a wrong number cannot pass unseen. Each entry is a list
# of lower-case fragments; a product matches when its name starts with one.
BY_NAME = {
    "Hotels and restaurants": ["hotel and restaurant"],
    "Vehicles": ["motor vehicles, trailers and semi-trailers"],
    "Furnishings and equipment": ["furniture; other manufactured goods",
                                  "machinery and equipment n.e.c.",
                                  "electrical machinery and apparatus"],
    "Public administration and defence": ["public administration and defence"],
}
# WORKED: sector groups, by name.
WORKED = {
    "Finance and insurance": ["financial intermediation services, except",
                              "insurance and pension funding",
                              "services auxiliary to financial intermediation"],
    "Real estate and renting": ["real estate services",
                                "renting services of machinery"],
    "Other business services": ["other business services"],
}


def pick(names, fragments):
    out = [i + 1 for i, nm in enumerate(names)
           if any(nm.lower().startswith(f) for f in fragments)]
    return out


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
    Fh = exio.employment.F
    rows = [s for s in Fh.index if str(s).startswith("Employment hours")]
    hrs = Fh.loc[rows].sum(axis=0).values.astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        e = np.where(x > 0, hrs / x, 0.0)

    n = A.shape[0]
    regions = [r for r, _ in idx]
    n_prod = n // len(set(regions))
    names = [str(s) for _, s in idx[:n_prod]]
    pnum = np.array([i % n_prod + 1 for i in range(n)])
    is_us = np.array([r == "US" for r in regions])

    Y = exio.Y
    cols = [c for c in Y.columns if c[0] == "US" and str(c[1]).startswith(FC)]
    y = Y[cols].sum(axis=1).values.astype(np.float64)
    pop = US_POP_M * 1e6

    IA = np.eye(n) - A
    print("solving (I-A)^T m = e ...")
    m = np.linalg.solve(IA.T, e)                 # hours per M-EUR of final demand
    print("solving (I-A) q = y ...")
    q = np.linalg.solve(IA, y)                   # output needed for US consumption
    worked = e * q                               # M.hr worked, by producing sector

    h_of = lambda prods: float(m @ np.where(np.isin(pnum, prods), y, 0.0)) * 1e6 / pop
    eur_of = lambda prods: float(np.where(np.isin(pnum, prods), y, 0.0).sum())
    trade_h = h_of(TRADE)
    goods_eur = eur_of(sorted(GOODS))

    def bought(prods):
        g = [p for p in prods if p in GOODS]
        share = eur_of(g) / goods_eur if g else 0.0
        return h_of(prods) + trade_h * share

    out = dict(total=h_of(list(range(1, n_prod + 1))), trade=trade_h,
               bought={}, picked={}, worked={}, worked_in_us={})
    for k, prods in FIXED.items():
        out["bought"][k] = bought(prods)
        out["picked"][k] = [f"{p} {names[p - 1]}" for p in prods]
    for k, frags in BY_NAME.items():
        prods = pick(names, frags)
        out["bought"][k] = bought(prods)
        out["picked"][k] = [f"{p} {names[p - 1]}" for p in prods]
    tot_worked = float(worked.sum()) * 1e6 / pop
    out["worked_total"] = tot_worked
    out["worked_in_us_total"] = float(worked[is_us].sum()) * 1e6 / pop
    for k, frags in WORKED.items():
        prods = pick(names, frags)
        sel = np.isin(pnum, prods)
        out["worked"][k] = float(worked[sel].sum()) * 1e6 / pop
        out["worked_in_us"][k] = float(worked[sel & is_us].sum()) * 1e6 / pop
        out["picked"]["WORKED " + k] = [f"{p} {names[p - 1]}" for p in prods]
    json.dump(out, open(CACHE, "w"), indent=1)
    return out


def load() -> dict:
    return json.load(open(CACHE))


def show(o):
    print(f"all US consumption, bought reading : {o['total']:8.1f} h a person a year")
    print(f"all US consumption, worked reading : {o['worked_total']:8.1f} h")
    print(f"  of it worked inside the US       : {o['worked_in_us_total']:8.1f} h "
          f"({100 * o['worked_in_us_total'] / o['worked_total']:.1f}%)")
    print(f"retail and wholesale, bought as an item: {o['trade']:.1f} h")
    print("\nBOUGHT (with the trade share of goods)")
    for k, v in o["bought"].items():
        print(f"  {k:<36}{v:8.1f} h")
    print("\nWORKED in sector groups behind US consumption")
    for k, v in o["worked"].items():
        print(f"  {k:<36}{v:8.1f} h   inside the US {o['worked_in_us'][k]:7.1f} h")
    print("\nPRODUCTS PICKED")
    for k, v in o["picked"].items():
        print(f"  {k}: {v if len(v) <= 4 else str(v[:3]) + ' ... ' + str(len(v)) + ' products'}")


# ---- self-tests: each can fail ----
def test_totals_agree_with_essentials():
    o, ess = load(), json.load(open(ESSENTIALS))["US"]
    assert abs(o["total"] - ess["total"]) < 1.0, (o["total"], ess["total"])
    for k in ("Food eaten at home", "Clothing and footwear", "Health and social care"):
        assert abs(o["bought"][k] - ess["categories"][k]) < 1.0, (k, o["bought"][k])
    print(f"[ok] L2: total {o['total']:.1f} h, food at home {o['bought']['Food eaten at home']:.1f} h, "
          f"clothing {o['bought']['Clothing and footwear']:.1f} h agree with essentials.py")


def test_two_readings_have_one_total():
    o = load()
    assert abs(o["total"] - o["worked_total"]) < 0.01 * o["total"], (o["total"], o["worked_total"])
    print(f"[ok] bought total {o['total']:.1f} h = worked total {o['worked_total']:.1f} h")


def test_every_name_row_picked_a_product():
    o = load()
    for k, v in o["picked"].items():
        assert len(v) >= 1, k
    assert len(o["picked"]["Furnishings and equipment"]) == 3, o["picked"]["Furnishings and equipment"]
    assert len(o["picked"]["WORKED Finance and insurance"]) == 3
    print("[ok] every row picked by name found its products")


def test_domestic_share_is_a_share():
    o = load()
    s = o["worked_in_us_total"] / o["worked_total"]
    assert 0.2 < s < 0.9, s
    print(f"[ok] share of the hours worked inside the US: {s:.3f}")


def run_tests():
    for f in (test_totals_agree_with_essentials, test_two_readings_have_one_total,
              test_every_name_row_picked_a_product, test_domestic_share_is_a_share):
        f()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests(); return
    o = load() if a.show else compute()
    show(o)


if __name__ == "__main__":
    main()
