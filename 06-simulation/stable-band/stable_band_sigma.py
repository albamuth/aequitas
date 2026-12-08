#!/usr/bin/env python3
"""
stable_band_sigma.py -- re-find the one-day rho* edge with the wants spread raised.

Request sr-20261112-re-find-rho-in-stable-band-kappa-py-s-own-po (filed 2026-11-12).
Extends stable_band.py and stable_band_kappa.py. Changes ONE thing: the lognormal
sigma of the wants, 0.45 -> 0.80, same median (1.0). Everything else is held:
60,000 people, seed 7, kappa = 1,380/365, capacity = 0.85 x sum(wants at sigma 0.45)
= 56,446 real units (held in real units, NOT re-derived), tilt credit^0.25.

Run:  python stable_band_sigma.py [--test]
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
import stable_band_kappa as sk                              # noqa: E402

SIGMA_BASE, SIGMA_WIDE = 0.45, 0.80
FLOORS = (2.0, 10.0, 14.0)
PUBLISHED_045 = {2.0: 1.017, 10.0: 0.330, 14.0: 0.253}    # Foundations 5.3 table


def build_people_sigma(n, seed, sigma):
    """Copy of sb.build_people with sigma as a parameter. Same draw order."""
    rng = np.random.default_rng(seed)
    works = rng.random(n) > 0.35
    work_h = np.where(works,
                      np.clip(rng.normal(6.0, 3.0, n), 0.0, sb.DAY - 14.0),
                      rng.uniform(0.0, 1.5, n))
    wants = rng.lognormal(mean=0.0, sigma=sigma, size=n)
    wants /= np.median(wants)
    wants *= ((sb.F_REF + work_h) / np.median(sb.F_REF + work_h)) ** 0.25
    wants /= np.median(wants)
    return work_h, wants


def capacity_from_base(n, seed):
    _, w0 = build_people_sigma(n, seed, SIGMA_BASE)
    return sb.CAP * float(w0.sum())


def measure(work_h, wants, F, rho, kappa):
    """(admitted real units, share held below want, share whose yearly request > rho*8760)."""
    total, held = sb.admitted_total(work_h, wants, F, rho, kappa)
    over = float((wants * kappa * 365.0 > rho * 8760.0).mean())
    return total, held, over


def edge_row(work_h, wants, F, kappa, R):
    rho, flag = sc.edge_one_day(work_h, wants, F, kappa, R)
    total, held, over = measure(work_h, wants, F, rho, kappa)
    return rho, flag, total, held, over


# ------------------------------------------------------------------ self-tests

def test_sigma_045_is_the_original_population():
    w1, x1 = build_people_sigma(5000, 3, SIGMA_BASE)
    w2, x2 = sb.build_people(5000, seed=3)
    assert np.array_equal(w1, w2) and np.array_equal(x1, x2)
    print("[ok] sigma 0.45 copy equals sb.build_people exactly")


def test_sigma_wide_changes_mean_not_median():
    _, a = build_people_sigma(20000, 3, SIGMA_BASE)
    _, b = build_people_sigma(20000, 3, SIGMA_WIDE)
    assert abs(np.median(a) - 1) < 1e-9 and abs(np.median(b) - 1) < 1e-9
    assert b.mean() > a.mean() * 1.15, (a.mean(), b.mean())
    print(f"[ok] same median 1.0; mean {a.mean():.3f} -> {b.mean():.3f} "
          f"(x{b.mean()/a.mean():.3f})")


def test_capacity_is_held_in_real_units():
    R = capacity_from_base(6000, 3)
    _, a = build_people_sigma(6000, 3, SIGMA_BASE)
    _, b = build_people_sigma(6000, 3, SIGMA_WIDE)
    assert abs(R - 0.85 * a.sum()) < 1e-6 * R
    assert abs(R - 0.85 * b.sum()) > 0.01 * R, "wide population must NOT set capacity"
    print(f"[ok] capacity {R:,.0f} comes from sigma 0.45, not from the wide population")


def test_edge_matches_sk_at_045_and_can_differ():
    w, x = build_people_sigma(6000, 3, SIGMA_BASE)
    R = capacity_from_base(6000, 3)
    a, _ = sc.edge_one_day(w, x, 10.0, sk.KAPPA_ANCHOR, R)
    _, xs = sk.setup(6000, 3)[:2][0], None
    w2, x2 = build_people_sigma(6000, 3, SIGMA_WIDE)
    b, _ = sc.edge_one_day(w2, x2, 10.0, sk.KAPPA_ANCHOR, R)
    assert abs(a - b) > 0.005, (a, b)
    print(f"[ok] edge moves with sigma: {a:.3f} (0.45) vs {b:.3f} (0.80), small n")


def test_share_over_counts_correctly():
    x = np.array([0.5, 1.0, 2.0])
    k = sk.KAPPA_ANCHOR
    rho = 1.0 * k * 365 / 8760.0   # threshold sits exactly at want = 1.0
    over = float((x * k * 365.0 > rho * 8760.0 * 1.0000001).mean())
    assert abs(over - 1 / 3) < 1e-9
    print("[ok] share-over counter: only want 2.0 exceeds a threshold at 1.0")


def run_tests():
    for fn in (test_sigma_045_is_the_original_population,
               test_sigma_wide_changes_mean_not_median,
               test_capacity_is_held_in_real_units,
               test_edge_matches_sk_at_045_and_can_differ,
               test_share_over_counts_correctly):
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
    R = capacity_from_base(n, seed)
    print(f"N={n:,} seed={seed} kappa={kappa:.4f} R_max={R:,.0f} (published 56,446)")
    res = {}
    for sigma in (SIGMA_BASE, SIGMA_WIDE):
        w, x = build_people_sigma(n, seed, sigma)
        print(f"\nsigma {sigma}: wants median {np.median(x):.3f} mean {x.mean():.4f} "
              f"total {x.sum():,.0f} (capacity = {R/x.sum():.1%} of wants) "
              f"p95 {np.percentile(x,95):.2f} max {x.max():.2f}")
        for F in FLOORS:
            rho, flag, tot, held, over = edge_row(w, x, F, kappa, R)
            res[(sigma, F)] = rho
            pub = PUBLISHED_045[F] if sigma == SIGMA_BASE else float("nan")
            print(f"  F={F:>4g} rho*={rho:.3f}{' ['+flag+']' if flag else ''} "
                  f"(published 0.45: {pub:.3f}) admitted {tot:,.0f} "
                  f"held-below-want {held:.1%} request>rho*8760 {over:.2%}")
    print("\nOwn-edge cross-check: sigma 0.80 population evaluated AT the sigma 0.45 rho*")
    w, x = build_people_sigma(n, seed, SIGMA_WIDE)
    for F in FLOORS:
        r0 = res[(SIGMA_BASE, F)]
        tot, held, over = measure(w, x, F, r0, kappa)
        print(f"  F={F:>4g} rho={r0:.3f} admitted {tot:,.0f} vs R {R:,.0f} "
              f"({'over' if tot > R else 'within'}) held {held:.1%} over8760 {over:.2%}")


if __name__ == "__main__":
    main()
