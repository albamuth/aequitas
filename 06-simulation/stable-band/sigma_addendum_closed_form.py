#!/usr/bin/env python3
"""
sigma_addendum_closed_form.py -- request sr-20261120-addendum-to-sr-20261112-re-find-rho-in-stabl

In the sigma 0.80 sample (60,000 people, seed 7, capacity 56,446, kappa 1,380/365),
print the share whose yearly request exceeds rho x 8,760 at BOTH rho = 0.330 (the
sigma 0.45 edge) and the sigma 0.80 rho*, at F = 2, 10, 14, beside the q4 closed form
at the same rho. Report the difference between the two sample rows.

DECLARED BEFORE THE FIRST RUN (also in RESULTS_sigma_addendum.md):
  1. Level: at F=10, rho=0.330, the sample share is within 17.74% +/- 1.5 points.
     (If it is not, the sample never matched the closed form: tilt or population mismatch.)
  2. Level: at F=10, rho*=0.371, the sample share is within closed form +/- 1.5 points.
  3. Size: the F=10 difference (0.330 row minus rho* row) is between 2.0 and 5.0 points
     (closed form says about 3.5).
  4. Direction: the share falls as rho rises, in every F row (could fail only if rho* < 0.330 -- F=2 has rho* 0.998 > 0.330 so it must fall; check anyway).
  Failure: a sample-minus-closed-form gap above 1.5 points at either rho.

Run:  python sigma_addendum_closed_form.py [--test]
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import stable_band as sb                      # noqa: E402
import stable_band_kappa as sk                # noqa: E402
import stable_band_sigma as ss                # noqa: E402

SIGMA_Q4 = 0.80
MEDIAN_H = 1380.0
YEAR_H = 8760.0
FLOORS = (2.0, 10.0, 14.0)
OLD_EDGE_RHO = 0.330


def closed_form_pct(rho, median=MEDIAN_H, sigma=SIGMA_Q4):
    """P(lognormal(median, sigma) > rho*8760), in percent. Same formula as gated_vs_locked.py."""
    z = math.log(rho * YEAR_H / median) / sigma
    return 100.0 * 0.5 * math.erfc(z / math.sqrt(2.0))


def sample_share_pct(wants, kappa, rho):
    return 100.0 * float((wants * kappa * 365.0 > rho * YEAR_H).mean())


# ---------------------------------------------------------------- self-tests
def test_closed_form_known_values():
    # 17.74 is the closed form at the unrounded sigma 0.45 rho* (about 0.3299); 17.77 at 0.330 exactly.
    assert abs(closed_form_pct(0.330) - 17.77) < 0.01, closed_form_pct(0.330)
    assert abs(closed_form_pct(0.330) - 17.74) < 0.05
    assert abs(closed_form_pct(1.017) - 0.99) < 0.02, closed_form_pct(1.017)
    print("[ok] closed form gives 17.77 at rho 0.330 (17.74 quoted at unrounded rho*) and 0.99 at 1.017")


def test_sample_counter_exact():
    k = sk.KAPPA_ANCHOR
    x = np.array([0.5, 1.0, 2.0, 4.0])
    rho = 1.5 * k * 365 / YEAR_H           # threshold at want 1.5
    assert abs(sample_share_pct(x, k, rho) - 50.0) < 1e-9
    print("[ok] sample counter: 2 of 4 wants above a threshold at 1.5")


def test_sample_tracks_closed_form_on_pure_lognormal():
    # Pure lognormal, median 1, no tilt: sample must match closed form within noise.
    # This test can fail if the counter or the closed form has a wrong constant.
    rng = np.random.default_rng(11)
    x = rng.lognormal(0.0, SIGMA_Q4, 400_000)
    x /= np.median(x)
    got = sample_share_pct(x, sk.KAPPA_ANCHOR, 0.330)
    assert abs(got - closed_form_pct(0.330)) < 0.4, (got, closed_form_pct(0.330))
    print(f"[ok] pure lognormal sample {got:.2f}% vs closed form {closed_form_pct(0.330):.2f}%")


def test_closed_form_falls_with_rho():
    assert closed_form_pct(0.330) > closed_form_pct(0.371) > closed_form_pct(1.0)
    print("[ok] closed form falls as rho rises")


def run_tests():
    for fn in (test_closed_form_known_values, test_sample_counter_exact,
               test_sample_tracks_closed_form_on_pure_lognormal,
               test_closed_form_falls_with_rho):
        fn()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests()
        return
    n, seed = sb.N, sb.RNG_SEED
    kappa = sk.KAPPA_ANCHOR
    R = ss.capacity_from_base(n, seed)
    w, x = ss.build_people_sigma(n, seed, ss.SIGMA_WIDE)
    print(f"N={n:,} seed={seed} kappa={kappa:.4f} R={R:,.0f} (published 56,446) "
          f"wants median {np.median(x):.4f} mean {x.mean():.4f}")
    print(f"{'F':>3} {'rho':>7} {'row':>9} {'sample%':>9} {'people':>8} "
          f"{'closed%':>9} {'gap(pts)':>9} {'admitted':>9}")
    for F in FLOORS:
        rho_star, flag = ss.sc.edge_one_day(w, x, F, kappa, R)
        rows = []
        for label, rho in (("old 0.330", OLD_EDGE_RHO), ("new rho*", rho_star)):
            s = sample_share_pct(x, kappa, rho)
            cnt = int((x * kappa * 365.0 > rho * YEAR_H).sum())
            c = closed_form_pct(rho)
            tot, held = sb.admitted_total(w, x, F, rho, kappa)
            rows.append((rho, s))
            print(f"{F:>3g} {rho:>7.4f} {label:>9} {s:>9.3f} {cnt:>8,} {c:>9.3f} "
                  f"{s - c:>+9.3f} {tot:>9,.0f}{' ['+flag+']' if flag and label=='new rho*' else ''}")
        print(f"    difference (old row minus new row): sample {rows[0][1]-rows[1][1]:+.3f} pts; "
              f"closed form {closed_form_pct(rows[0][0])-closed_form_pct(rows[1][0]):+.3f} pts")


if __name__ == "__main__":
    main()
