"""Cannot-pass arm: score the rubric's 12 self-tests at every floor of the
27-point grid against KNOWN-GOOD populations, and report which tests fail.

Answers simulation request `sr-20260923-run-the-rubric-s-12-self-tests-at-every-floo`
(record obj-20260923-self-council-inert-cells-fail-not-pass).

WHY THIS ARM
------------
A known-BAD input at each floor cannot reach the fault, because the affected
tests already fail on an honest population (floor_sweep.py arm A). The mirror
arm asks: if the population is built to satisfy each test, does any test still
fail at some floor? A test that fails on a population built to pass it is a
test that cannot pass at that floor (the instrument is inert there).

THE POPULATIONS (all draw credit in [F, 24], 200,000 accounts)
--------------------------------------------------------------
  G1  built-to-pass   the rest of the population sits at or below 24 - 0.25 h,
                      and EXACTLY round(S * N) accounts sit at the 24 h cap
                      (S = 0.26%, the saturated fraction the baseline has at
                      F = 10, where it passes all 12). Saturated fraction is
                      the same at every floor and every seed.
  G0  Foundations-    nobody at the wall (Foundations 5.5.5: "nobody reaches
      consistent      it"). Same body as G1, no capped accounts.
  A   baseline        the code as it stands (reference; floor_sweep.py arm A).

G1 is built from what the tests need (a reachable cap held by a small group,
a gap below it). The question is whether that is ENOUGH at every floor. G0 is
the population the theory describes, and is NOT built to pass.

Run:
    python known_good_sweep.py            # sweeps, prints tables
    python known_good_sweep.py --test     # this file's own self-tests
"""

import argparse
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import floor_sweep as fs                    # noqa: E402
dcs, rub = fs.dcs, fs.rub

FLOORS = fs.FLOORS
S_DEFAULT = 0.0026
GAP = 0.25          # h below the cap that every non-saturated account stays


def make_draw(s, sd_divisor=5.3):
    def draw(n=dcs.N, rng=None):
        rng = rng or dcs.RNG
        band = dcs.DAY - dcs.F
        works = rng.random(n) > 0.35
        w = np.where(works,
                     np.clip(rng.normal(0.5 * band, band / sd_divisor, n), 0, band - GAP),
                     rng.uniform(0, 1.5, n))
        c = dcs.F + np.minimum(w, band - GAP)
        k = int(round(s * n))
        if k:
            c[rng.choice(n, size=k, replace=False)] = dcs.DAY
        return c
    return draw


G1 = make_draw(S_DEFAULT)
G0 = make_draw(0.0)


def sweep(draw):
    rows = []
    for f in FLOORS:
        ran, fails = fs.score_at(f, draw)
        rows.append((f, ran, fails, fs.saturation_at(f, draw)))
    return rows


def short(fails):
    return [x.split()[0] for x in fails]


def show(label, rows):
    print(f"\nARM {label}")
    print(f"  {'F':>5} {'sat':>7}  result")
    for f, ran, fails, sat in rows:
        v = f"ALL {ran} PASS" if not fails else f"{len(fails)} FAIL: {', '.join(short(fails))}"
        print(f"  {f:5.1f} {sat:6.3%}  {v}")
    npass = sum(1 for r in rows if not r[2])
    print(f"  floors where all 12 pass: {npass} of {len(rows)}")
    tally = {}
    for _, _, fails, _ in rows:
        for t in short(fails):
            tally[t] = tally.get(t, 0) + 1
    if tally:
        print("  failures per test (floors out of 27): " +
              ", ".join(f"{k}:{v}" for k, v in sorted(tally.items())))
    return npass, tally


def run():
    print("=" * 78)
    print("CANNOT-PASS ARM: KNOWN-GOOD POPULATIONS ON THE 27-FLOOR GRID")
    print(f"N={dcs.N:,} per cell, seed {fs.SEED}, S={S_DEFAULT:.2%}, gap {GAP} h")
    print("=" * 78)
    out = {}
    for label, d in (("A  baseline (reference)", fs.arm_baseline),
                     ("G1 built-to-pass, 0.26% at the wall", G1),
                     ("G0 Foundations-consistent, 0% at the wall", G0)):
        out[label] = show(label, sweep(d))

    print("\nSATURATED-FRACTION SCAN OF G1 (floors 2, 10, 14)")
    print(f"  {'S':>7}  " + "  ".join(f"F={f:>4}" for f in (2.0, 10.0, 14.0)))
    for s in (0.0, 0.0005, 0.001, 0.0026, 0.005, 0.009, 0.0125, 0.02):
        d = make_draw(s)
        cells = []
        for f in (2.0, 10.0, 14.0):
            _, fails = fs.score_at(f, d)
            cells.append("pass" if not fails else "F:" + "".join(short(fails)).replace("b", "b") )
        print(f"  {s:7.3%}  " + "  ".join(f"{c:>6}" for c in cells))
    return 0


def self_tests():
    fails = []

    def check(name, cond, detail=""):
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f"   {detail}" if detail else ""))
        if not cond:
            fails.append(name)

    for f in (1.0, 10.0, 14.0):
        dcs.set_floor(f)
        c = G1(dcs.N, np.random.default_rng(1))
        check(f"1 G1 saturates exactly {round(S_DEFAULT*dcs.N)} accounts at F={f}",
              int((c >= dcs.DAY - 1e-9).sum()) == round(S_DEFAULT * dcs.N))
        check(f"2 G1 stays inside [F, 24] at F={f}",
              c.min() >= dcs.F - 1e-9 and c.max() <= dcs.DAY + 1e-9)
    dcs.set_floor(10.0)
    c0 = G0(dcs.N, np.random.default_rng(1))
    check("3 G0 has nobody at the wall", int((c0 >= dcs.DAY - 1e-9).sum()) == 0)
    _, f0 = fs.score_at(10.0, G0)
    check("4 the harness can FAIL: G0 at F=10 fails the wall tests",
          any(x.startswith(("6", "7")) for x in f0), f"fails {short(f0)}")
    _, f1 = fs.score_at(10.0, G1)
    check("5 G1 passes all 12 at F=10 (reproduces the published pass)",
          not f1, f"fails {short(f1)}")
    ran, _ = fs.score_at(10.0, G1)
    check("6 the rubric's 12 tests are all scored", ran == 12, str(ran))
    print()
    if fails:
        print(f"{len(fails)} self-test(s) FAILED")
        return 1
    print("self-tests all pass.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    sys.exit(self_tests() if ap.parse_args().test else run())
