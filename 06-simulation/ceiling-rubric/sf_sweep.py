"""Sweep the saturated fraction s and the floor F INDEPENDENTLY, and classify each
of the rubric's 12 self-tests as invariant, monotone or sensitive on each axis.

Answers `sr-20260923-sweep-the-saturated-fraction-s-and-the-floor`
(record obj-20260923-nak-nanaz-fixture-domain-not-declared).

WHY s CAN NOW MOVE ALONE.  In floor_sweep.py the saturated fraction came out of
a clipped normal, so it moved whenever F or the spread moved.  Here s is SET:
exactly k = round(s * N) accounts are pinned at the 24-hour cap, and the other
accounts are drawn from a body that never reaches the cap (credit at most
F + 0.9 * (24 - F)).  The body's shape is a fixed fraction of the band 24 - F,
so changing F does not change s, and changing s does not change the body.

THE DECLARED CLASSES are in EXPECTED below, written BEFORE the first run.  They
are compared with what came back by `compare()`.

Run:   python sf_sweep.py            full 27 x 27 grid
       python sf_sweep.py --test     this file's self-tests
"""

import argparse
import contextlib
import io
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "disparity-ceiling"))

import disparity_ceiling_sim as dcs   # noqa: E402
import ceiling_rubric as rub          # noqa: E402

N = 200_000
SEED = 20261123
FLOORS = [1.0 + 0.5 * i for i in range(27)]
# s grid: zero, then 26 log-spaced values from 2 accounts in 200,000 up to one half.
S_GRID = [0.0] + [float(x) for x in np.geomspace(1e-5, 0.5, 26)]
assert len(FLOORS) == 27 and len(S_GRID) == 27

TESTS = ["1", "2", "3", "4", "5", "6", "7", "8", "8b", "9", "10", "11"]

# --------------------------------------------------------------------------
# DECLARED BEFORE THE FIRST RUN.  (class on s, class on F, reason)
#   invariant = same verdict at every point of the axis, at every value of the other
#   monotone  = verdict changes at most once along the axis, at every value of the other
#   sensitive = anything else
# --------------------------------------------------------------------------
EXPECTED = {
    "1":  ("invariant", "invariant", "hashes a frozen dict"),
    "2":  ("invariant", "invariant", "checks a file name"),
    "3":  ("invariant", "invariant", "checks CEILING == 24/F after set_floor"),
    "4":  ("monotone",  "invariant", "the top-1% deletion changes nothing once s >= 1%"),
    "5":  ("invariant", "invariant", "30 h exceeds 24 h at any s, any F"),
    "6":  ("monotone",  "invariant", "needs at least one pinned account: step at s = 0"),
    "7":  ("monotone",  "invariant", "spread is 0 only if somebody is pinned: step at s = 0"),
    "8":  ("monotone",  "invariant", "a random fifth removes every pinned account only when k is tiny"),
    "8b": ("monotone",  "invariant", "top 1% deletion moves the maximum only while s < 1%"),
    "9":  ("monotone",  "invariant", "inflation lifts the maximum to the cap only when nobody is pinned: step at s = 0"),
    "10": ("invariant", "invariant", "30 h against a cap of 24 h moves the statistic by 6/F"),
    "11": ("invariant", "invariant", "checks a hard-coded False"),
}
# LEVEL declarations (statements about the size of a number):
#   L1  at s = 0 the failing set is a subset of {6, 7, 8, 9} and contains 6, 7 and 9,
#       at every one of the 27 floors  (the 2026-09-22 sweep found 6, 7, 9 fail
#       on a population with nobody at the wall)
#   L2  test 8b flips from pass to fail at a saturated fraction between 0.5% and 1.5%
#   L3  at least 9 of the 12 tests are invariant on the F axis
#   L4  the number of grid cells (of 729) where all 12 pass is at least 600


def draw_pinned(s, n=None, rng=None):
    """Population with exactly round(s*n) accounts at the cap."""
    n = N if n is None else n
    rng = rng or dcs.RNG
    F, DAY = dcs.F, dcs.DAY
    b = DAY - F
    works = rng.random(n) > 0.35
    w = np.where(works, 0.9 * b * rng.beta(2.0, 2.0, n), rng.uniform(0, 1.5, n))
    c = F + np.minimum(w, 0.9 * b)          # body never reaches the cap
    k = int(round(s * n))
    if k:
        c[rng.permutation(n)[:k]] = DAY
    return c


FAIL_RE = re.compile(r"^\s*\[FAIL\]\s+(\S+)", re.M)
PASS_RE = re.compile(r"^\s*\[PASS\]\s+(\S+)", re.M)


def score_cell(F, s):
    """Run the rubric's 12 self-tests at one (F, s). Returns (set of passed ids, set of failed ids, true s)."""
    dcs.set_floor(F)
    dcs.RNG = np.random.default_rng(SEED)
    original = dcs.draw_population
    dcs.draw_population = lambda n=None, rng=None: draw_pinned(s, n, rng)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rub.self_tests()
    finally:
        dcs.draw_population = original
    out = buf.getvalue()
    passed = set(PASS_RE.findall(out))
    failed = set(FAIL_RE.findall(out))
    # test 4 prints its pass under a long name beginning "4"
    return passed, failed


def classify(seq_list):
    """seq_list: list of verdict sequences (True=pass) along one axis, one per value of the other axis."""
    # invariant ON THIS AXIS: the verdict never changes as this axis moves, at any
    # value of the other axis. (It may still differ between values of the other axis.)
    if all(len(set(seq)) == 1 for seq in seq_list):
        return "invariant"
    changes = [sum(1 for a, b in zip(seq, seq[1:]) if a != b) for seq in seq_list]
    # monotone: every sequence changes at most once, and always in the same direction
    dirs = set()
    for seq in seq_list:
        for a, b in zip(seq, seq[1:]):
            if a != b:
                dirs.add((a, b))
    if max(changes) <= 1 and len(dirs) <= 1:
        return "monotone"
    return "sensitive"


def run():
    t0 = time.time()
    grid = {}   # (iF, iS) -> (passed, failed)
    for iF, F in enumerate(FLOORS):
        for iS, s in enumerate(S_GRID):
            grid[(iF, iS)] = score_cell(F, s)
        print(f"  F={F:4.1f} done  ({time.time() - t0:5.0f}s)", flush=True)
    return grid


def verdict(grid, t, iF, iS):
    passed, failed = grid[(iF, iS)]
    if t in failed:
        return False
    return True


def analyse(grid):
    rows = {}
    for t in TESTS:
        # axis s: one sequence per floor; axis F: one sequence per s
        seq_s = [[verdict(grid, t, iF, iS) for iS in range(27)] for iF in range(27)]
        seq_f = [[verdict(grid, t, iF, iS) for iF in range(27)] for iS in range(27)]
        cs, cf = classify(seq_s), classify(seq_f)
        nfail = sum(1 for iF in range(27) for iS in range(27) if not verdict(grid, t, iF, iS))
        rows[t] = dict(s=cs, F=cf, nfail=nfail, seq_s=seq_s, seq_f=seq_f)
    return rows


def flip_s(row):
    """The saturated fractions at which the verdict flips along s, across the 27 floors."""
    pts = set()
    for seq in row["seq_s"]:
        for i, (a, b) in enumerate(zip(seq, seq[1:])):
            if a != b:
                pts.add((S_GRID[i], S_GRID[i + 1], "pass->fail" if a else "fail->pass"))
    return sorted(pts)


def flip_f(row):
    pts = set()
    for seq in row["seq_f"]:
        for i, (a, b) in enumerate(zip(seq, seq[1:])):
            if a != b:
                pts.add((FLOORS[i], FLOORS[i + 1], "pass->fail" if a else "fail->pass"))
    return sorted(pts)


def compare(rows):
    out = []
    for t in TESTS:
        es, ef, why = EXPECTED[t]
        out.append((t, es, rows[t]["s"], es == rows[t]["s"], ef, rows[t]["F"], ef == rows[t]["F"], why))
    return out


def report(grid):
    rows = analyse(grid)
    print("\nCLASS PER TEST (declared -> observed)\n")
    print(f"  {'test':<4} {'axis s':<26} {'axis F':<26} cells failing of 729")
    for t, es, os_, oks, ef, of, okf, why in compare(rows):
        print(f"  {t:<4} {es:>9} -> {os_:<9} {'ok ' if oks else 'MISS'}   "
              f"{ef:>9} -> {of:<9} {'ok ' if okf else 'MISS'}   {rows[t]['nfail']}")
    print("\nFLIP POINTS ON s (pass/fail change between two adjacent grid values, any floor)")
    for t in TESTS:
        fs = flip_s(rows[t])
        if fs:
            print(f"  {t:<4} " + "; ".join(f"{a:.2e}..{b:.2e} {d}" for a, b, d in fs))
    print("\nFLIP POINTS ON F (any saturated fraction)")
    for t in TESTS:
        ff = flip_f(rows[t])
        if ff:
            print(f"  {t:<4} " + "; ".join(f"{a}..{b} {d}" for a, b, d in ff))
    # levels
    s0_fail = [set(grid[(iF, 0)][1]) for iF in range(27)]
    print("\nLEVEL CHECKS")
    print("  L1 failing set at s = 0, per floor:", sorted({tuple(sorted(x)) for x in s0_fail}))
    all_pass = sum(1 for k, (p, f) in grid.items() if not f)
    print(f"  L4 cells where all 12 pass: {all_pass} of 729")
    n_inv_f = sum(1 for t in TESTS if rows[t]["F"] == "invariant")
    print(f"  L3 tests invariant on F: {n_inv_f} of 12")
    return rows, all_pass


# ---------------------------------------------------------------- self-tests
def self_tests():
    fails = []

    def check(name, cond, detail=""):
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f"   {detail}" if detail else ""))
        if not cond:
            fails.append(name)

    # 1 the population really has the requested saturated fraction, at several floors
    ok = True
    det = []
    for F in (1.0, 10.0, 14.0):
        dcs.set_floor(F)
        for s in (0.0, 1e-5, 0.01, 0.5):
            c = draw_pinned(s, N, np.random.default_rng(1))
            got = float(np.mean(c >= dcs.DAY - 1e-9))
            if abs(got - round(s * N) / N) > 1e-12:
                ok = False
            det.append(f"{got:.5f}")
    check("1 the drawn saturated fraction equals the requested one", ok, " ".join(det[:4]))

    # 2 s does not move with F (the property floor_sweep.py lacked)
    sats = []
    for F in FLOORS:
        dcs.set_floor(F)
        c = draw_pinned(0.01, N, np.random.default_rng(1))
        sats.append(float(np.mean(c >= dcs.DAY - 1e-9)))
    check("2 s is identical at all 27 floors", max(sats) - min(sats) == 0.0, f"{sats[0]:.4f}")

    # 3 every credit lies in [F, 24]
    ok = True
    for F in (1.0, 14.0):
        dcs.set_floor(F)
        c = draw_pinned(0.3, N, np.random.default_rng(2))
        ok &= bool(c.min() >= F - 1e-9 and c.max() <= dcs.DAY + 1e-9)
    check("3 credit stays inside [F, 24]", ok)

    # 4 with s = 0 nobody is at the cap
    dcs.set_floor(10.0)
    c = draw_pinned(0.0, N, np.random.default_rng(3))
    check("4 at s = 0 nobody is at the cap", float(c.max()) < dcs.DAY - 1e-6, f"max {c.max():.3f}")

    # 5 the harness leaves the artifact's draw_population as it found it
    orig = dcs.draw_population
    score_cell(10.0, 0.01)
    check("5 score_cell restores draw_population", dcs.draw_population is orig)

    # 6 the harness can see a failure: the rubric's test 6 must fail at s = 0 (nobody at the wall)
    _, failed = score_cell(10.0, 0.0)
    check("6 the parser reports a known failure (test 6 at s = 0)", "6" in failed, f"failed {sorted(failed)}")

    # 7 and a known pass: all 12 at s = 0.26%, F = 10 (the baseline's own saturation)
    p, f = score_cell(10.0, 0.0026)
    check("7 the parser reports a known pass (s = 0.26%, F = 10)", not f and len(p) >= 12,
          f"passed {len(p)} failed {sorted(f)}")

    # 8 classify can return all three classes
    inv = classify([[True, True, True]])
    mono = classify([[True, True, False]])
    sens = classify([[True, False, True]])
    check("8 classify returns invariant, monotone and sensitive", (inv, mono, sens) == ("invariant", "monotone", "sensitive"),
          f"{inv} {mono} {sens}")

    # 9 mixed directions on different rows are NOT monotone
    mixed = classify([[True, False], [False, True]])
    check("9 opposite flips on two rows are called sensitive", mixed == "sensitive", mixed)

    # 10 a verdict that depends only on the OTHER axis is invariant on this one
    # (the first full run called this "monotone" and was wrong)
    flat_rows = classify([[True, True], [False, False]])
    check("10 rows that are flat but differ from each other are invariant", flat_rows == "invariant", flat_rows)

    print()
    if fails:
        print(f"{len(fails)} self-test(s) FAILED: {', '.join(fails)}")
        return 1
    print("10 self-tests, all pass.")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    args = ap.parse_args()
    if args.test:
        return self_tests()
    print(f"N={N} seed={SEED} grid 27 floors x 27 saturated fractions = 729 cells")
    grid = run()
    with open(os.path.join(HERE, "SF_GRID.csv"), "w") as fh:
        fh.write("F,s,failed\n")
        for (iF, iS), (_, failed) in sorted(grid.items()):
            fh.write(f"{FLOORS[iF]},{S_GRID[iS]:.6g},{'|'.join(sorted(failed))}\n")
    report(grid)
    return 0


if __name__ == "__main__":
    sys.exit(main())
