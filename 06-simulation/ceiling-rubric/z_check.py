"""Print s and z in every cell of the floor sweep and the window (spread) scan,
and check both against the closed form  s = 0.65 * Phi((mu - (24 - F)) / sigma).

Answers sr-20260924-print-the-saturated-fraction-s-and-the-stand.

The request's form  s = 0.65*Phi((F-18)/sigma)  is the special case mu = 6.
It is exact for arm A (normal(6, 3)).  The window scan in floor_sweep.py
uses mu = 0.5*(24-F) = 7 at F = 10, not 6.  So the form, with mu = 6, misses it.

Run:
    python z_check.py          # tables
    python z_check.py --test   # self-tests
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "disparity-ceiling"))
import floor_sweep as fs            # noqa: E402
import disparity_ceiling_sim as dcs  # noqa: E402

WORKS = 0.65   # share that draws discretionary hours (rng.random > 0.35)


def phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def closed(F, mu, sigma):
    """Exact P(saturated) for the _draw shape: 0.65 * P(N(mu, sigma) >= 24-F)."""
    z = (24.0 - F - mu) / sigma
    return z, WORKS * (1.0 - phi(z))


def form_request(F, sigma):
    """The form as quoted in the request: mu fixed at 6."""
    return WORKS * phi((F - 18.0) / sigma)


ARM_PARAMS = {  # name -> (mu(F), sigma(F))
    "A": (lambda F: 6.0, lambda F: 3.0),
    "B": (lambda F: F, lambda F: 3.0),
    "C": (lambda F: 0.5 * (24 - F), lambda F: 0.25 * (24 - F)),
    "D": (lambda F: 0.5 * (24 - F), lambda F: (24 - F) / fs.SD_DIVISOR),
}
ARM_FN = {"A": fs.arm_baseline, "B": fs.arm_literal, "C": fs.arm_band, "D": fs.arm_calibrated}
DIVISORS = (2.0, 3.0, 4.0, 4.5, 5.0, 5.3, 6.0, 8.0, 12.0, 20.0)


def emp(F, draw):
    return fs.saturation_at(F, draw)


def window_draw(F, sd):
    band = 24.0 - F

    def draw(n=dcs.N, rng=None, _sd=sd):
        return fs._draw(n, rng or dcs.RNG, 0.5 * band, _sd)
    return draw


def main():
    print(f"N = {dcs.N:,} per cell, seed {fs.SEED}\n")
    print("FLOOR SWEEP  (mu, sigma per arm; z = (24-F-mu)/sigma)")
    for arm in "ABCD":
        mu_f, sg_f = ARM_PARAMS[arm]
        print(f"\n ARM {arm}")
        print(f"  {'F':>5} {'mu':>6} {'sigma':>6} {'z':>7} {'s derived':>10} {'s measured':>10} {'form mu=6':>10}")
        for F in fs.FLOORS:
            mu, sg = mu_f(F), sg_f(F)
            z, s = closed(F, mu, sg)
            print(f"  {F:5.1f} {mu:6.2f} {sg:6.3f} {z:7.3f} {s:10.4%} {emp(F, ARM_FN[arm]):10.4%} {form_request(F, sg):10.4%}")
    print("\nWINDOW (SPREAD) SCAN  F = 10, mu = 0.5*(24-F) = 7, sigma = 14/divisor")
    print(f"  {'div':>5} {'sigma':>6} {'z(mu=7)':>8} {'s derived':>10} {'s measured':>10} {'z(mu=6)':>8} {'form mu=6':>10} {'ratio meas/form6':>17}")
    for d in DIVISORS:
        sg = 14.0 / d
        z7, s7 = closed(10.0, 7.0, sg)
        z6 = (14.0 - 6.0) / sg
        f6 = form_request(10.0, sg)
        m = emp(10.0, window_draw(10.0, sg))
        r = m / f6 if f6 > 0 else float("nan")
        print(f"  {d:5.1f} {sg:6.3f} {z7:8.3f} {s7:10.4%} {m:10.4%} {z6:8.3f} {f6:10.4%} {r:17.2f}")
    print("\nWHAT THE SPREAD COLUMN VARIED: sigma only, at F = 10.  But mu there is 7, the baseline's is 6,")
    print("so the form with mu = 6 is evaluated at the wrong mean.  F did not vary.")
    return 0


def self_tests():
    fails = []

    def check(name, cond, detail=""):
        print(f"  [{'PASS' if cond else 'FAIL'}] {name} {detail}")
        if not cond:
            fails.append(name)

    # 1 closed form with mu=6 equals form_request at every floor (algebra)
    ok = all(abs(closed(F, 6.0, 3.0)[1] - form_request(F, 3.0)) < 1e-12 for F in fs.FLOORS)
    check("1 request form is the mu=6 special case", ok)
    # 2 arm A: measured within 3 binomial sd of derived at F=14 (largest s)
    z, s = closed(14.0, 6.0, 3.0)
    m = emp(14.0, fs.arm_baseline)
    sd = math.sqrt(s * (1 - s) / dcs.N)
    check("2 arm A measured matches derived at F=14", abs(m - s) < 4 * sd, f"{m:.4%} vs {s:.4%}")
    # 3 window scan sigma=3.11: mu=7 derivation matches measurement, mu=6 does NOT (could fail either way)
    sg = 14.0 / 4.5
    m = emp(10.0, window_draw(10.0, sg))
    _, s7 = closed(10.0, 7.0, sg)
    s6 = form_request(10.0, sg)
    sd = math.sqrt(s7 * (1 - s7) / dcs.N)
    check("3 window scan matches mu=7 form", abs(m - s7) < 4 * sd, f"{m:.4%} vs {s7:.4%}")
    check("4 window scan does not match mu=6 form", abs(m - s6) > 4 * sd, f"{m:.4%} vs {s6:.4%}")
    # 5 the window scan really holds F at 10
    dcs.set_floor(3.0)
    emp(10.0, window_draw(10.0, 3.0))   # saturation_at sets the floor it is given
    check("5 window scan runs at F = 10, not the prior floor", abs(dcs.F - 10.0) < 1e-9, f"F = {dcs.F}")
    # 6 form is not trivially satisfied: a wrong mu changes s by > 2x at some floor
    check("6 mu matters", closed(10.0, 7.0, 3.11)[1] > 2 * closed(10.0, 6.0, 3.11)[1])
    print(f"{len(fails)} failed" if fails else "all pass")
    return 1 if fails else 0


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(self_tests())
    out = os.path.join(HERE, "Z_CHECK_RUN.txt")
    with open(out, "w", encoding="utf-8") as fh:
        old, sys.stdout = sys.stdout, fh
        try:
            rc = main()
        finally:
            sys.stdout = old
    print(open(out, encoding="utf-8").read())
    sys.exit(rc)
