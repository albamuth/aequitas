#!/usr/bin/env python3
"""
stable_band_services_anchor.py -- rho* with services off the receiver, care at the
sealed anchor-basis figure (HEALTH_SHARE.md case B).

Request sr-20261130-second-addendum-to-sr-20261129-addendum-to-s.
Declared first in SERVICES_ANCHOR_DECLARED.md. Reuses stable_band_services.py.

    care off the receiver = 180 (care services) + 6 (insurance administration) = 186 h
    drugs and devices 33 h stay on the receiver (Foundations 5.3)
    list a = care + schooling 87              -> S = 273
    list b = a + land transport 59 + post 13  -> S = 345

Run:  python stable_band_services_anchor.py [--test]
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
import stable_band_services as ss                           # noqa: E402

CARE_OFF = 180.0 + 6.0                                      # 186 h
DRUGS_ON = 33.0
ANCHOR_B = ss.ANCHOR_H - CARE_OFF                           # 1,194
LISTS = {"a: care+schooling": ("care", "schooling"),
         "b: all four": ("care", "schooling", "transport", "post")}
ARMS = ("cap", "nocap_scaled", "nocap")
LABEL = {"cap": "cap (services use gated capacity)",
         "nocap_scaled": "COUNTERFACTUAL nocap_scaled",
         "nocap": "COUNTERFACTUAL nocap"}
LOWER = {"a": 595 / 730, "b": 523 / 730}


def S_of(names):
    return ss.list_hours(names, CARE_OFF)


# ---------------------------------------------------------------- self-tests
def test_basis():
    assert ANCHOR_B == 1194.0, ANCHOR_B
    assert ss.ANCHOR_H - 1194.0 == CARE_OFF
    assert S_of(LISTS["a: care+schooling"]) == 273.0
    assert S_of(LISTS["b: all four"]) == 345.0
    print("[ok] S = 273 (a) and 345 (b); anchor basis 1,194")


def test_zero_services_reproduce_kappa():
    ss.test_zero_services_reproduce_the_kappa_run()


def test_scaling_identity_at_new_S():
    w, x, _, R = skp.setup(6000, 3)
    base, _ = sc.edge_one_day(w, x, 2.0, ss.KAPPA, R)
    for S in (273.0, 345.0):
        s = S / ss.ANCHOR_H
        e, fl = ss.edge_one_day(w, x, 2.0, S, "nocap_scaled", R)
        assert fl == "" and abs(e - (1 - s) * base) < 0.01, (S, e, (1 - s) * base)
    print("[ok] nocap_scaled = (1 - s) x S=0 edge at S = 273 and 345")


def test_cap_edge_is_below_scaled_edge():
    w, x, _, R = skp.setup(6000, 3)
    for S in (273.0, 345.0):
        c, _ = ss.edge_one_day(w, x, 2.0, S, "cap", R)
        n, _ = ss.edge_one_day(w, x, 2.0, S, "nocap_scaled", R)
        assert c < n - 0.02, (S, c, n)
    print("[ok] capacity use puts the cap edge below the scaled edge")


def test_drugs_on_receiver_matter():
    # if drugs (33 h) were also taken off, S rises by 33 and the edge must fall
    w, x, _, R = skp.setup(6000, 3)
    a, _ = ss.edge_one_day(w, x, 2.0, 273.0, "cap", R)
    b, _ = ss.edge_one_day(w, x, 2.0, 273.0 + DRUGS_ON, "cap", R)
    assert b < a - 0.01, (a, b)
    print(f"[ok] leaving drugs on the receiver raises the edge: {a:.3f} vs {b:.3f} if they came off")


def run_tests():
    for fn in (test_basis, test_zero_services_reproduce_kappa, test_scaling_identity_at_new_S,
               test_cap_edge_is_below_scaled_edge, test_drugs_on_receiver_matter):
        fn()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    if ap.parse_args().test:
        run_tests()
        return
    w, x, _, R = skp.setup()
    n = len(w)
    base, _ = sc.edge_one_day(w, x, 2.0, ss.KAPPA, R)
    print(f"N={n:,} seed={sb.RNG_SEED} R_max={R:,.0f} wants_total={x.sum():,.0f} M={sc.M_PRIMARY} "
          f"age seeds {ss.SEEDS}")
    print(f"care off receiver {CARE_OFF:g} h (180 care services + 6 insurance admin); "
          f"drugs and devices {DRUGS_ON:g} h stay on; anchor basis {ANCHOR_B:g} h")
    print("basket figures used on both sides: schooling 87, land transport 59, post and telecoms 13")
    print(f"S = 0 one-day edge at F = 2 on the full population: {base:.4f}")
    print()
    for F in (2.0, 10.0):
        for lname, names in LISTS.items():
            S = S_of(names)
            s = S / ss.ANCHOR_H
            print(f"-- list {lname}  S {S:g}  s {s:.4f}  F={F:g}  gated wants {(1-s)*x.sum():,.0f}  "
                  f"(1-s) x S=0 edge = {(1-s)*base:.4f}")
            for arm in ARMS:
                lim = ss.limit(arm, S, x, R)
                od, fo = ss.edge_one_day(w, x, F, S, arm, R)
                cv, cf = [], set()
                for sd in ss.SEEDS:
                    e, fl = ss.edge_cum(w, x, sc.draw_ages(n, sd), F, S, arm, R)
                    cv.append(e)
                    cf.add(fl)
                cv = np.array(cv)
                cflag = "" if cf == {""} else "/".join(sorted(f or "ok" for f in cf))
                print(f"   {LABEL[arm]:<38} limit {lim:>9,.0f} | one-day {sc.fmt(od, fo):>10} | "
                      f"cum {cv.mean():.4f} (sd {cv.std():.5f}) {cv.min():.4f}..{cv.max():.4f} {cflag} | "
                      f"ratio {cv.mean()/od:.3f}", flush=True)
    print()
    print("lower edges at F = 2: list a 595/730 = %.4f; list b 523/730 = %.4f" % (LOWER["a"], LOWER["b"]))
    print("lower edges at F = 10: list a 595/3650 = %.4f; list b 523/3650 = %.4f" % (595/3650, 523/3650))


if __name__ == "__main__":
    main()
