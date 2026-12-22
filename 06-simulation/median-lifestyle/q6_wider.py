"""
q6_wider.py -- q6_payers.py for every EXIOBASE 3 region (44 countries + 5 rest-of-world regions).

Same basis as q6_payers.py: EXIOBASE 3, 2022, pxp, hours per person per year,
AIC_HOURS = HH + NPISH + GOV_IND. Averages only: no middle-fifth step, no world total,
no world median.

Declared before the first run: DECLARED_WIDER.md (the data-gap rule and the outcomes).

Run:   python q6_wider.py            # compute (about 3-4 min), writes q6_wider_result.json
       python q6_wider.py --show     # print from the saved result
       python q6_wider.py --test     # self-tests (need the saved result)
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
CACHE = os.path.join(HERE, "q6_wider_result.json")
OLD = os.path.join(HERE, "q6_payers_result.json")

PUBLIC_ADMIN = 173
TRADE = [152, 153, 154, 155]          # as essentials-basket/logistics_chain.py reading C
GAP_FRACTION = 0.25                   # DECLARED_WIDER.md

# Population, millions, 2022. The first 23 are q6_payers.py's. The rest are typed in from memory
# (UN World Population Prospects 2022, rounded) because no population table is on this machine.
# UNVERIFIED. The five rest-of-world figures are rough sums of the countries each region holds,
# and which countries EXIOBASE puts in each region was not checked.
from q6_payers import POP_M as OLD_POP        # noqa: E402

NEW_POP = {
    "BG": 6.8, "CY": 0.92, "EE": 1.33, "HR": 3.85, "HU": 9.7, "LT": 2.8, "LU": 0.65,
    "LV": 1.88, "MT": 0.52, "RO": 19.0, "SI": 2.1, "SK": 5.4,
    "CN": 1412.0, "BR": 215.3, "IN": 1417.2, "MX": 127.5, "RU": 144.0, "TR": 85.3,
    "TW": 23.3, "ID": 275.5, "ZA": 60.4,
}
REGION_POP = {"WA": 1150.0, "WL": 320.0, "WE": 70.0, "WF": 1350.0, "WM": 380.0}
REGION_NAME = {"WA": "Rest of Asia and Pacific", "WL": "Rest of Latin America",
               "WE": "Rest of Europe", "WF": "Rest of Africa", "WM": "Rest of Middle East"}
POP_M = {**OLD_POP, **NEW_POP, **REGION_POP}
WANTED = ["IN", "CN", "BR", "MX", "ID", "ZA", "TR", "RU"]


def compute() -> dict:
    import pymrio
    from scipy.linalg import lu_factor, lu_solve
    print("parsing EXIOBASE 3 (~2 min)...")
    exio = pymrio.parse_exiobase3(path=ZIP)
    x = exio.x["indout"].values.astype(np.float64)
    idx = exio.Z.index
    regions = np.array([str(r) for r, _ in idx])
    sectors = [str(s) for _, s in idx]
    codes = list(dict.fromkeys(regions))
    assert len(codes) == 49, len(codes)
    missing = [c for c in codes if c not in POP_M]
    assert not missing, f"no population for {missing}"
    Z = exio.Z.values.astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        inv_x = np.where(x > 0, 1.0 / x, 0.0)
    IA = np.eye(len(x)) - Z * inv_x[np.newaxis, :]
    del Z
    F = exio.employment.F
    rows = [s for s in F.index if str(s).startswith("Employment hours")]
    print("labour rows summed:", rows)
    hrs = F.loc[rows].sum(axis=0).values.astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        e = np.where(x > 0, hrs / x, 0.0)
    print("factorising (I - A) ...")
    lu = lu_factor(IA, overwrite_a=True, check_finite=False)
    m = lu_solve(lu, e, trans=1, check_finite=False)              # (I-A)^T m = e

    n_prod = len(regions) // len(codes)
    pnum = np.array([i % n_prod + 1 for i in range(len(regions))])
    is_admin = pnum == PUBLIC_ADMIN
    Y = exio.Y
    hh_name = "Final consumption expenditure by households"
    out = {"_meta": dict(labour_rows=rows, n_prod=n_prod, pop_m=POP_M)}
    for c in codes:
        pop = POP_M[c]
        per = lambda v: float(v) / pop
        col = lambda test: Y[[k for k in Y.columns if k[0] == c and test(str(k[1]))]] \
            .sum(axis=1).values.astype(np.float64)
        hh = col(lambda s: s == hh_name)
        npish = col(lambda s: "non-profit" in s)
        gov = col(lambda s: "government" in s)
        r = dict(HH=per(m @ hh), NPISH=per(m @ npish),
                 GOV_IND=per(m @ np.where(is_admin, 0.0, gov)),
                 GOV_COLL=per(m @ np.where(is_admin, gov, 0.0)))
        r["AIC_HOURS"] = r["HH"] + r["NPISH"] + r["GOV_IND"]
        y_aic = hh + npish + np.where(is_admin, 0.0, gov)
        worked = e * lu_solve(lu, y_aic, check_finite=False)      # hours, by where and in what they were worked
        home = per(worked[regions == c].sum())
        r.update(pop_m=pop, home=home, abroad=per(worked.sum()) - home,
                 spend_eur=float(y_aic.sum()) / pop)               # Y is in million EUR, pop in millions
        h_own = hrs[regions == c]                                  # hours worked in the nation's own sectors
        pn = pnum[regions == c]
        r["trade_h_per_resident"] = per(h_own[np.isin(pn, TRADE)].sum())
        r["all_home_work_per_resident"] = per(h_own.sum())
        r["top_products"] = None
        out[c] = r
        if c == "IE":                                              # request item (5)
            by_prod = m * y_aic                                    # hours behind each product bought
            tot = {}
            for s, p, v in zip(sectors, pnum, by_prod):
                tot[(int(p), s)] = tot.get((int(p), s), 0.0) + float(v)
            top = sorted(tot.items(), key=lambda kv: -kv[1])[:10]
            r["top_products"] = [dict(n=k[0], name=k[1], h=v / pop) for k, v in top]
            # the same hours, by where in the world's economy they were worked (by sector, summed over regions)
            w_sec = {}
            for s, p, v in zip(sectors, pnum, worked):
                w_sec[(int(p), s)] = w_sec.get((int(p), s), 0.0) + float(v)
            top2 = sorted(w_sec.items(), key=lambda kv: -kv[1])[:10]
            r["top_sectors_worked"] = [dict(n=k[0], name=k[1], h=v / pop) for k, v in top2]
            ie_home = {}
            for s, p, v, rg in zip(sectors, pnum, worked, regions):
                if rg == "IE":
                    ie_home[(int(p), s)] = ie_home.get((int(p), s), 0.0) + float(v)
            top3 = sorted(ie_home.items(), key=lambda kv: -kv[1])[:10]
            r["top_sectors_worked_in_ireland"] = [dict(n=k[0], name=k[1], h=v / pop) for k, v in top3]
        print(f"  {c}: HH {r['HH']:.0f}  AIC-matched {r['AIC_HOURS']:.0f}")
    json.dump(out, open(CACHE, "w"), indent=1)
    return out


def gap_rule(out: dict) -> dict:
    """The declared rule. Reference = median of shop hours per resident over the 23 nations already run."""
    ref = float(np.median([out[c]["trade_h_per_resident"] for c in OLD_POP]))
    share_ref = float(np.median([out[c]["trade_h_per_resident"] / out[c]["all_home_work_per_resident"] for c in OLD_POP]))
    flags = {}
    for c, v in out.items():
        if c.startswith("_"):
            continue
        flags[c] = dict(gap=v["trade_h_per_resident"] < GAP_FRACTION * ref,
                        share=v["trade_h_per_resident"] / v["all_home_work_per_resident"],
                        share_low=v["trade_h_per_resident"] / v["all_home_work_per_resident"] < GAP_FRACTION * share_ref)
    return dict(ref=ref, share_ref=share_ref, flags=flags)


def show(out: dict):
    g = gap_rule(out)
    W = 118
    print("=" * W)
    print("Q6 WIDER -- hours per person per year, EXIOBASE 3, 2022, averages. AIC_HOURS = HH + NPISH + GOV_IND")
    print(f"Data-gap rule: shop+wholesale hours per resident < {GAP_FRACTION} x {g['ref']:.1f} h (median of the 23 old nations). Shop-share ref {g['share_ref']:.1%}.")
    print("=" * W)
    print(f"  {'':4}{'name':27}{'pop M':>8}{'HH':>7}{'NPISH':>7}{'GOVind':>8}{'GOVcoll':>9}{'AIC_HOURS':>11}"
          f"{'abroad':>8}{'h/kEUR':>8}{'shop h':>8}{'shop%':>7}  flag")
    rows = [(c, v) for c, v in out.items() if not c.startswith("_")]
    for c, v in sorted(rows, key=lambda kv: -kv[1]["AIC_HOURS"]):
        f = g["flags"][c]
        name = ("REGION: " + REGION_NAME[c]) if c in REGION_NAME else ("old 23" if c in OLD_POP else "")
        flag = ("DATA GAP" if f["gap"] else "") + (" (shop share low)" if f["share_low"] else "")
        print(f"  {c:4}{name:27}{v['pop_m']:8.2f}{v['HH']:7.0f}{v['NPISH']:7.0f}{v['GOV_IND']:8.0f}{v['GOV_COLL']:9.0f}"
              f"{v['AIC_HOURS']:11.0f}{v['abroad'] / (v['home'] + v['abroad']):8.0%}"
              f"{v['AIC_HOURS'] / v['spend_eur'] * 1000:8.1f}{v['trade_h_per_resident']:8.0f}{100 * f['share']:6.1f}%  {flag}")
    print("=" * W)
    ie = out["IE"]
    print("IRELAND -- ten largest product groups by hours behind what Irish people consume (h per person per year, worked anywhere):")
    for t in ie["top_products"]:
        print(f"   {t['n']:4d}  {t['name'][:60]:60}{t['h']:8.1f}")
    print("IRELAND -- ten sectors where those hours were worked, anywhere in the world:")
    for t in ie["top_sectors_worked"]:
        print(f"   {t['n']:4d}  {t['name'][:60]:60}{t['h']:8.1f}")
    print("IRELAND -- ten sectors where the hours worked IN Ireland were worked:")
    for t in ie["top_sectors_worked_in_ireland"]:
        print(f"   {t['n']:4d}  {t['name'][:60]:60}{t['h']:8.1f}")
    print("=" * W)


def run_tests():
    out = json.load(open(CACHE))
    old = json.load(open(OLD))
    worst = 0.0
    for c, v in old.items():                                           # D1
        for k in ("HH", "NPISH", "GOV_IND", "GOV_COLL", "AIC_HOURS"):
            d = abs(out[c][k] - v[k])
            worst = max(worst, d)
            assert d < 0.5, (c, k, out[c][k], v[k])
    print(f"[ok] D1: the 23 old nations reproduce q6_payers_result.json on all five readings, worst gap {worst:.4f} h")
    for c, v in out.items():
        if c.startswith("_"):
            continue
        assert min(v[k] for k in ("HH", "NPISH", "GOV_IND", "GOV_COLL")) >= 0, c
        assert abs(v["home"] + v["abroad"] - v["AIC_HOURS"]) < 1.0, (c, v["home"], v["abroad"], v["AIC_HOURS"])
        assert abs(v["AIC_HOURS"] - (v["HH"] + v["NPISH"] + v["GOV_IND"])) < 1e-6
    print("[ok] 49 regions: readings non-negative; home + abroad = AIC_HOURS; AIC_HOURS = HH + NPISH + GOV_IND")
    assert len([c for c in out if not c.startswith("_")]) == 49
    g = gap_rule(out)
    old_flagged = {c for c in OLD_POP if g["flags"][c]["gap"]}
    assert old_flagged == {"ES", "PL"}, old_flagged                    # D7
    print(f"[ok] D7: the rule flags exactly {sorted(old_flagged)} among the 23 old nations")
    # the rule can fail: a shop figure of 3 h in a made-up nation must be flagged, 100 h must not
    assert 3.0 < GAP_FRACTION * g["ref"] < 100.0
    print(f"[ok] rule sanity: line is {GAP_FRACTION * g['ref']:.1f} h; 3 h falls under it and 100 h does not")
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests()
        return 0
    out = json.load(open(CACHE)) if a.show else compute()
    show(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
