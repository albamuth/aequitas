#!/usr/bin/env python3
"""
stable_band_services.py -- the US-method upper edge rho* with an essential list's
services taken off the receiver's debit.

Requests sr-20261128-us-method-stable-band-with-services-off-the- and its
addendum sr-20261129-addendum-to-sr-20261128-us-method-stable-ban.
Declared first in SERVICES_DECLARED.md. Extends stable_band_kappa.py.

MODEL
    One unit = one median year of lifestyle = 1,380 h (the anchor).
    A person who wants w units has s*w units of listed services, s = S/1380.
    Services are never refused. The rest, (1-s)*w, is gated.
    gated request   = w * kappa_g * 365   with kappa_g = (1380 - S)/365
    past debit      = (1380 - S) h/yr * age    (rebuilt at the same lower rate)
    real gated units admitted = admitted_h / (kappa * 365),  kappa = 1380/365
    arm "cap"  : rationing iff gated + s*sum(w) <= R_max   (services use capacity)
    arm "nocap": rationing iff gated           <= R_max   (services use none)
    arm "nocap_scaled": rationing iff gated    <= (1-s)*R_max   (sensitivity)

Run:  python stable_band_services.py [--test]
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import stable_band as sb                                    # noqa: E402
import stable_band_cumulative as sc                         # noqa: E402
import stable_band_kappa as skp                             # noqa: E402

ANCHOR_H = float(skp.ANCHOR["value"])                       # 1,380
KAPPA = skp.KAPPA_ANCHOR
BASKET = {"care": None, "schooling": 87.0, "transport": 59.0, "post": 13.0}
SEEDS = sc.AGE_SEEDS
FLOORS = (2.0, 10.0)
CARE = (253.0, 218.0)
LISTS = {"a: care+schooling": ("care", "schooling"),
         "b: all four": ("care", "schooling", "transport", "post")}
ARMS = ("cap", "nocap", "nocap_scaled")
LOWER = {"a": (595 / 730, 625 / 730), "b": (523 / 730, 553 / 730)}   # F = 2, broad basket


def list_hours(names, care_h):
    return sum(care_h if n == "care" else BASKET[n] for n in names)


def limit(arm, S, wants, R):
    """Largest gated real-unit total that still counts as rationing."""
    s = S / ANCHOR_H
    if arm == "cap":
        return R - s * wants.sum()
    if arm == "nocap":
        return R
    if arm == "nocap_scaled":
        return (1.0 - s) * R
    raise ValueError(arm)


def one_day_gated(w, x, F, rho, S):
    kg = (ANCHOR_H - S) / 365.0
    return sb.admitted_total(w, x, F, rho, kg)[0] * kg / KAPPA


def cum_gated_max(w, x, ages, F, rho, S, M=sc.M_PRIMARY):
    kg = (ANCHOR_H - S) / 365.0
    p = sc.run_path(w, x, ages, F, rho, kg, M, past_rate=ANCHOR_H - S)
    return float((p * kg / KAPPA).max())


def edge_one_day(w, x, F, S, arm, R):
    lim = limit(arm, S, x, R)
    if lim <= 0:
        return sc.RHO_LO, "below"
    return sc.bisect_edge(lambda r: one_day_gated(w, x, F, r, S) <= lim)


def edge_cum(w, x, ages, F, S, arm, R, M=sc.M_PRIMARY):
    lim = limit(arm, S, x, R)
    if lim <= 0:
        return sc.RHO_LO, "below"
    return sc.bisect_edge(lambda r: cum_gated_max(w, x, ages, F, r, S, M) <= lim)


# =============================================================================
# self-tests -- each can fail
# =============================================================================

def _small(n=6000, seed=3):
    return skp.setup(n, seed)


def test_zero_services_reproduce_the_kappa_run():
    w, x, _, R = _small()
    ag = sc.draw_ages(len(w), 11)
    for F in (2.0, 10.0):
        a, _ = sc.edge_one_day(w, x, F, KAPPA, R)
        b, fb = edge_one_day(w, x, F, 0.0, "cap", R)
        assert fb == "" and abs(a - b) < 0.005, (F, a, b)
        c, _ = sc.edge_cumulative(w, x, ag, F, KAPPA, R, M=20)
        d, fd = edge_cum(w, x, ag, F, 0.0, "cap", R, M=20)
        assert fd == "" and abs(c - d) < 0.005, (F, c, d)
    print("[ok] S = 0 reproduces stable_band_kappa one-day and cumulative edges")


def test_nocap_scaled_is_the_scaling_identity():
    w, x, _, R = _small()
    for S in (340.0, 412.0):
        s = S / ANCHOR_H
        base, _ = sc.edge_one_day(w, x, 2.0, KAPPA, R)
        e, fl = edge_one_day(w, x, 2.0, S, "nocap_scaled", R)
        assert fl == "" and abs(e - (1 - s) * base) < 0.01, (S, e, (1 - s) * base)
    print("[ok] nocap_scaled one-day edge = (1 - s) x the S = 0 edge")


def test_capacity_use_lowers_the_edge():
    w, x, _, R = _small()
    S = 412.0
    cap, _ = edge_one_day(w, x, 2.0, S, "cap", R)
    nc, fn = edge_one_day(w, x, 2.0, S, "nocap", R)
    assert cap < nc - 0.05 or fn == "censored", (cap, nc, fn)
    print(f"[ok] services using capacity lower the edge: {cap:.3f} < {nc:.3f}{' (censored)' if fn else ''}")


def test_services_that_exceed_capacity_report_below():
    w, x, _, R = _small()
    S = 0.9 * ANCHOR_H                                      # s = 0.9 > 0.85
    e, fl = edge_one_day(w, x, 2.0, S, "cap", R)
    assert fl == "below", (e, fl)
    print("[ok] services above capacity are flagged 'below', not given an edge")


def test_past_debit_rate_matters_in_the_cumulative_edge():
    w, x, _, R = _small()
    ag = sc.draw_ages(len(w), 11)
    S = 412.0
    kg = (ANCHOR_H - S) / 365.0
    lim = limit("cap", S, x, R)
    a = sc.bisect_edge(lambda r: float((sc.run_path(w, x, ag, 10.0, r, kg, 20, past_rate=ANCHOR_H - S)
                                        * kg / KAPPA).max()) <= lim)[0]
    b = sc.bisect_edge(lambda r: float((sc.run_path(w, x, ag, 10.0, r, kg, 20, past_rate=ANCHOR_H)
                                        * kg / KAPPA).max()) <= lim)[0]
    assert abs(a - b) > 0.005, (a, b)
    print(f"[ok] past debit rate matters: cumulative edge {a:.3f} (968) vs {b:.3f} (1,380)")


def test_larger_list_gives_lower_edge():
    w, x, _, R = _small()
    e1, _ = edge_one_day(w, x, 2.0, 305.0, "cap", R)
    e2, _ = edge_one_day(w, x, 2.0, 412.0, "cap", R)
    assert e2 < e1, (e1, e2)
    print(f"[ok] a larger list lowers the capacity-using edge: {e1:.3f} -> {e2:.3f}")


def run_tests():
    for fn in (test_zero_services_reproduce_the_kappa_run,
               test_nocap_scaled_is_the_scaling_identity,
               test_capacity_use_lowers_the_edge,
               test_services_that_exceed_capacity_report_below,
               test_past_debit_rate_matters_in_the_cumulative_edge,
               test_larger_list_gives_lower_edge):
        fn()
    print("\nAll self-tests passed.")


# =============================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests()
        return

    w, x, kappa_old, R = skp.setup()
    n = len(w)
    print(f"N={n:,} seed={sb.RNG_SEED} kappa={KAPPA:.4f} R_max={R:,.0f} wants_total={x.sum():,.0f} "
          f"M={sc.M_PRIMARY} age seeds {SEEDS}")
    print("basket figures (essentials-basket/RESULTS.md): care 253, schooling 87, "
          "land transport 59, post and telecoms 13; care 218 = Foundations 3.9 (healthcare share of 1,380)")
    print()
    print("row: list | care | S | s | arm | F | gated limit (units) | one-day rho* | "
          "cumulative mean (sd) min..max | cum/one-day")
    for F in FLOORS:
        for lname, names in LISTS.items():
            for care in CARE:
                S = list_hours(names, care)
                s = S / ANCHOR_H
                gated_wants = (1 - s) * x.sum()
                for arm in ARMS:
                    lim = limit(arm, S, x, R)
                    od, fo = edge_one_day(w, x, F, S, arm, R)
                    cv, cf = [], set()
                    for sd in SEEDS:
                        e, fl = edge_cum(w, x, sc.draw_ages(n, sd), F, S, arm, R)
                        cv.append(e)
                        cf.add(fl)
                    cv = np.array(cv)
                    cflag = "" if cf == {""} else "/".join(sorted(f or "ok" for f in cf))
                    print(f"{lname:<18} care {care:>3g} S {S:>4g} s {s:.4f} {arm:<13} F={F:>2g} "
                          f"limit {lim:>9,.0f} (gated wants {gated_wants:,.0f}) | "
                          f"one-day {sc.fmt(od, fo):>10} | cum {cv.mean():.3f} (sd {cv.std():.4f}) "
                          f"{cv.min():.3f}..{cv.max():.3f} {cflag} | ratio {cv.mean()/od:.3f}",
                          flush=True)
    print()
    print("lower edges at F = 2 (broad basket, 730 = 2 x 365): list a 595/730 = %.3f (to 625/730 = %.3f); "
          "list b 523/730 = %.3f (to 553/730 = %.3f)" % (LOWER["a"] + LOWER["b"]))


if __name__ == "__main__":
    main()
