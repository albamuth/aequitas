#!/usr/bin/env python3
"""
world_hours.py -- hours of work in the world in 2022, product by product.

Two readings (EXIOBASE 3, 2022, pxp, 200 products, 49 regions):
  WORKED  hours worked in the industry that makes the product. A column of the
          table; no model.
  BOUGHT  hours behind the product when a final buyer gets it, with every
          supplier back along the chain: m = e (I-A)^-1, times final demand.
          Split by kind of final buyer.

Writes all 200 rows to world_hours_result.json. Grouping into categories is a
later step.

Run:  python world_hours.py          # parse EXIOBASE (~3 min), write the cache
      python world_hours.py --show   # print the cache
      python world_hours.py --test   # the declared checks W1, W2, W3
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
CACHE = os.path.join(HERE, "world_hours_result.json")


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
    hrs = Fh.loc[rows].sum(axis=0).values.astype(np.float64)     # M.hr
    with np.errstate(divide="ignore", invalid="ignore"):
        e = np.where(x > 0, hrs / x, 0.0)
    # hours in a cell with no output cannot be passed along the chain
    lost = float(hrs[x <= 0].sum())

    n = A.shape[0]
    regions = [r for r, _ in idx]
    region_list = list(dict.fromkeys(regions))
    n_prod = n // len(region_list)
    names = [str(s) for _, s in idx[:n_prod]]
    pnum = np.array([i % n_prod for i in range(n)])

    Y = exio.Y
    cats = list(dict.fromkeys(str(c[1]) for c in Y.columns))
    Ycat = np.zeros((n, len(cats)))
    for j, c in enumerate(cats):
        cols = [col for col in Y.columns if str(col[1]) == c]
        Ycat[:, j] = Y[cols].sum(axis=1).values.astype(np.float64)

    print("solving (I-A)^T m = e ...")
    m = np.linalg.solve((np.eye(n) - A).T, e)        # M.hr per M-EUR of final demand

    worked = np.zeros(n_prod)
    np.add.at(worked, pnum, hrs)
    bought = np.zeros((n_prod, len(cats)))
    eur = np.zeros((n_prod, len(cats)))
    for j in range(len(cats)):
        np.add.at(bought[:, j], pnum, m * Ycat[:, j])
        np.add.at(eur[:, j], pnum, Ycat[:, j])
    worked_by_region = {}
    for r in region_list:
        sel = np.array([rr == r for rr in regions])
        w = np.zeros(n_prod)
        np.add.at(w, pnum[sel], hrs[sel])
        worked_by_region[r] = [round(float(v), 3) for v in w]

    # hours behind what the final buyers of each region buy, by product
    bought_by_buyer = {}
    eur_by_buyer = {}
    for r in region_list:
        cols = [col for col in Y.columns if str(col[0]) == r]
        yr = Y[cols].sum(axis=1).values.astype(np.float64)
        hb = np.zeros(n_prod)
        eb = np.zeros(n_prod)
        np.add.at(hb, pnum, m * yr)
        np.add.at(eb, pnum, yr)
        bought_by_buyer[r] = [round(float(v), 3) for v in hb]
        eur_by_buyer[r] = [round(float(v), 3) for v in eb]

    # hours behind each cell's whole output, its own and its suppliers'
    chain = m * x
    chain_by_region = {}
    for r in region_list:
        sel = np.array([rr == r for rr in regions])
        w = np.zeros(n_prod)
        np.add.at(w, pnum[sel], chain[sel])
        chain_by_region[r] = [round(float(v), 3) for v in w]

    out = dict(
        unit="million hours a year; final demand in million EUR",
        year=2022,
        products=names,
        buyers=cats,
        worked=[float(v) for v in worked],
        bought=[[float(v) for v in row] for row in bought],
        final_demand_eur=[[float(v) for v in row] for row in eur],
        worked_by_region=worked_by_region,
        chain_by_region=chain_by_region,
        bought_by_buyer_region=bought_by_buyer,
        final_demand_eur_by_buyer_region=eur_by_buyer,
        hours_in_cells_without_output=lost,
    )
    json.dump(out, open(CACHE, "w"), indent=0)
    return out


def load() -> dict:
    return json.load(open(CACHE))


def totals(o):
    w = float(sum(o["worked"]))
    b = float(sum(sum(r) for r in o["bought"]))
    farm = float(sum(o["worked"][:14]))
    return w, b, farm


def show(o):
    w, b, farm = totals(o)
    print(f"world hours worked : {w / 1e6:6.3f} trillion")
    print(f"world hours bought : {b / 1e6:6.3f} trillion")
    print(f"hours in cells with no output: {o['hours_in_cells_without_output'] / 1e6:.4f} trillion")
    print(f"farm hours (products 1-14): {farm / 1e6:6.3f} trillion = {100 * farm / w:.1f}%")
    print("buyers:", o["buyers"])
    print(f"\n{'#':>3} {'product':<62}{'worked':>10}{'bought':>10}   (billion hours)")
    for i, nm in enumerate(o["products"]):
        print(f"{i + 1:>3} {nm[:60]:<62}{o['worked'][i] / 1e3:10.2f}{sum(o['bought'][i]) / 1e3:10.2f}")


# ---- the declared checks: each can fail ----
def test_w1_world_total():
    w, _, _ = totals(load())
    assert 5.5e6 <= w <= 7.5e6, f"W1 fails: {w / 1e6:.3f} trillion hours"


def test_w2_bought_equals_worked():
    o = load()
    w, b, _ = totals(o)
    w_net = w - o["hours_in_cells_without_output"]
    assert abs(b - w_net) / w_net < 0.001, f"W2 fails: bought {b:.0f}, worked {w_net:.0f}"


def test_w3_farm_share():
    w, _, farm = totals(load())
    assert 0.20 <= farm / w <= 0.45, f"W3 fails: farm share {farm / w:.3f}"


def run_tests():
    bad = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print("pass", name)
            except AssertionError as err:
                bad += 1
                print("FAIL", name, err)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        raise SystemExit(1 if run_tests() else 0)
    o = load() if a.show else compute()
    show(o)


if __name__ == "__main__":
    main()
