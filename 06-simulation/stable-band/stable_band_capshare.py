#!/usr/bin/env python3
"""
stable_band_capshare.py -- sweep the capacity share CAP in stable_band_payers.py.

Request sr-20261126-sweep-the-capacity-share-cap-illustrative-0- (filed 2026-11-26).
Peer capacity = CAP x W / ratio, W = total wants (66,407 at seed 7, N=60,000).
CAP = 0.85 reproduces stable_band_payers.py (778,955 / (h/100)).

Run:  python stable_band_capshare.py [--test]
"""
from __future__ import annotations
import argparse, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stable_band as sb                      # noqa: E402
import stable_band_cumulative as sc           # noqa: E402
import stable_band_methods as sm              # noqa: E402
import stable_band_payers as sp               # noqa: E402

CAPS = (0.75, 0.80, 0.85, 0.90, 0.95)
ROWS = (("US (control)", 1.000), ("Germany, Japan", 0.836), ("France", 0.858), ("Sweden", 0.873))
FLOORS = (2.0, 10.0, 14.0)


def cap_capacity(cap, ratio, W):
    return cap * W / ratio


# ---- self-tests (each can fail) ----
def test_cap085_reproduces_payers():
    W = 66_407.0
    for ratio in (1.0, 0.836, 0.858, 0.873):
        a = cap_capacity(0.85, ratio, W)
        b = sp.capacity_of(sp.h_of(ratio))
        assert abs(a - b) / b < 2e-4, (ratio, a, b)
    print("[ok] CAP=0.85 reproduces the payers capacity within 0.02%")


def test_edge_exists_iff_ratio_gt_cap():
    w, x = sb.build_people(6000, seed=3)
    W = x.sum()
    k = sm.kappa_of(sp.h_of(0.836))
    _, fl_hi = sc.edge_one_day(w, x, 10.0, k, cap_capacity(0.80, 0.836, W))   # ratio > cap: numeric
    _, fl_lo = sc.edge_one_day(w, x, 10.0, k, cap_capacity(0.90, 0.836, W))   # ratio < cap: censored
    assert fl_hi == "" and fl_lo == "censored", (fl_hi, fl_lo)
    print("[ok] ratio>CAP numeric; ratio<CAP censored")


def test_edge_monotone_in_cap():
    w, x = sb.build_people(6000, seed=3)
    W = x.sum()
    k = sm.kappa_of(sp.h_of(0.873))
    a, _ = sc.edge_one_day(w, x, 10.0, k, cap_capacity(0.75, 0.873, W))
    b, _ = sc.edge_one_day(w, x, 10.0, k, cap_capacity(0.80, 0.873, W))
    assert b > a, (a, b)
    print(f"[ok] edge rises with CAP: {a:.3f} < {b:.3f}")


def run_tests():
    for f in (test_cap085_reproduces_payers, test_edge_exists_iff_ratio_gt_cap,
              test_edge_monotone_in_cap, sp.test_us_control_reproduces_published_edges):
        f()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--caps", type=float, nargs="+", default=None,
                    help="CAP values to run (default 0.75-0.95; addendum sr-20261127: 0.70 1.00)")
    ap.add_argument("--peers", nargs="+", default=None,
                    help='peer ratios as name=ratio, for example "Germany=0.815"; default is the set of 2026-10-30')
    a = ap.parse_args()
    if a.test:
        run_tests(); return
    global CAPS, ROWS
    if a.peers:
        ROWS = (("US (control)", 1.000),) + tuple((q.split("=")[0], float(q.split("=")[1])) for q in a.peers)
    if a.caps:
        CAPS = tuple(a.caps)
    w, x = sb.build_people()
    n, W = len(w), x.sum()
    print(f"N={n:,} seed={sb.RNG_SEED} W={W:,.0f} ages {sc.AGE_SEEDS} M={sc.M_PRIMARY}")
    ages = {s: sc.draw_ages(n, s) for s in sc.AGE_SEEDS}
    for cap in CAPS:
        print(f"\n######## CAP = {cap:.2f} ########")
        for name, ratio in ROWS:
            h = sp.h_of(ratio); R = cap_capacity(cap, ratio, W); kap = sm.kappa_of(h)
            nar, bro = sm.baskets(h)
            print(f"\n== {name} ratio {ratio:.3f} h {h:.1f} kappa {kap:.4f} capacity {R:,.0f} ({R/W/1:.3f} x wants)"
                  f"  edge-expected={'yes' if ratio > cap else 'no'}")
            for F in FLOORS:
                od, fo = sc.edge_one_day(w, x, F, kap, R)
                cum = [sc.edge_cumulative(w, x, ages[s], F, kap, R, past_rate=kap * 365.0) for s in sc.AGE_SEEDS]
                cv = np.array([c[0] for c in cum]); cf = sorted({c[1] for c in cum})
                s1, sf1 = sm.sat_one_day(w, x, F, kap)
                sv = [sm.sat_cum(w, x, ages[s], F, kap) for s in sc.AGE_SEEDS]
                svv = np.array([v[0] for v in sv]); svf = sorted({v[1] for v in sv})
                be = h / (365.0 * F)
                ln_t, ln_b = sm.lower_edge(nar[1], F), sm.lower_edge(bro[1], F)
                print(f"F={F:g} be={be:.4f} | one-day {sc.fmt(od, fo)} | cum mean {cv.mean():.3f} sd {cv.std():.4f} {cf}"
                      f" | sat1 {sc.fmt(s1, sf1)} satcum {svv.mean():.3f} sd {svv.std():.4f} {svf}"
                      f" | lower nar {ln_t:.3f} bro {ln_b:.3f}"
                      f" | band nar: {sm.open_state(ln_t, od, fo)} bro: {sm.open_state(ln_b, od, fo)}")


if __name__ == "__main__":
    main()
