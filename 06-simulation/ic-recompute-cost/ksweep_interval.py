#!/usr/bin/env python3
"""The k sweep with TEN repeats, ratio published as an interval.

REQUEST sr-20261021-re-run-the-k-3-point-of-reweight-ratio-py-s-:
    Re-run the k = 3 point of reweight_ratio.py's k sweep with TEN repeats on
    the same stack, and publish the ratio as an interval (median and spread),
    not as the widest repeat range. Report whether the k = 3 point's 0.018
    miss above the fitted affine line falls inside that interval.

HOW. The line is fitted through all of k = 1, 3, 5, 10, so the k = 3 "miss"
needs the other k too. Every k is therefore re-run, and the runs are
INTERLEAVED: round 1 runs k = 1,3,5,10 once each, round 2 runs them again in
a rotated order, and so on for ten rounds. Machine drift between hours then
lands on every k alike, and each round yields its own line and its own k = 3
miss. Pass order (record check first or re-weight first) alternates by round.

    python ksweep_interval.py --test
    python ksweep_interval.py --events 1e8 --reps 10 --ks 1,3,5,10
"""
import argparse
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reweight_ratio import paired_pass  # noqa: E402
from ic_recompute_cost import SEED  # noqa: E402

BOOT = 20_000


def line_miss(ks, ratios, at=3):
    """Fit ratio = a + b*k through all points; return (a, b, miss at k=at)."""
    ks = np.asarray(ks, float)
    ratios = np.asarray(ratios, float)
    b, a = np.polyfit(ks, ratios, 1)
    i = list(ks).index(at)
    return float(a), float(b), float(ratios[i] - (a + b * at))


def pct(x, q):
    return float(np.percentile(x, q))


def bootstrap_miss(table, ks, at=3, n=BOOT, seed=1):
    """table[k] = array of per-round ratios. Resample rounds per k, refit."""
    rng = np.random.default_rng(seed)
    out = np.empty(n)
    for t in range(n):
        med = [np.median(rng.choice(table[k], size=len(table[k]))) for k in ks]
        out[t] = line_miss(ks, med, at)[2]
    return out


def self_tests():
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(f"  {'PASS' if cond else 'FAIL'}  {name}  {detail}")
        ok = ok and bool(cond)

    ks = [1, 3, 5, 10]
    # 1. an exactly straight set has zero miss
    check("exact line gives miss 0",
          abs(line_miss(ks, [0.012 + 0.122 * k for k in ks])[2]) < 1e-12)
    # 2. a bump at k=3 gives a positive miss (the test can see a bend)
    r = [0.012 + 0.122 * k for k in ks]; r[1] += 0.05
    check("a +0.05 bump at k=3 gives a positive miss", line_miss(ks, r)[2] > 0.02,
          f"{line_miss(ks, r)[2]:.4f}")
    # 3. bootstrap of a straight, noise-free table is centred on 0 and narrow
    t = {k: np.full(10, 0.012 + 0.122 * k) for k in ks}
    b = bootstrap_miss(t, ks, n=500)
    check("bootstrap of noise-free straight data is 0", np.abs(b).max() < 1e-9)
    # 4. bootstrap of a bent table excludes 0
    t = {k: np.full(10, 0.012 + 0.122 * k + (0.05 if k == 3 else 0)) for k in ks}
    t = {k: v + np.random.default_rng(k).normal(0, 0.003, 10) for k, v in t.items()}
    b = bootstrap_miss(t, ks, n=2000)
    check("bootstrap of a real bend excludes 0", pct(b, 2.5) > 0,
          f"[{pct(b, 2.5):.3f}, {pct(b, 97.5):.3f}]")
    # 5. bootstrap of straight noisy data includes 0
    t = {k: np.random.default_rng(k + 9).normal(0.012 + 0.122 * k, 0.01, 10) for k in ks}
    b = bootstrap_miss(t, ks, n=2000)
    check("bootstrap of straight noisy data includes 0",
          pct(b, 2.5) < 0 < pct(b, 97.5), f"[{pct(b, 2.5):.3f}, {pct(b, 97.5):.3f}]")
    # 6. a real paired pass at tiny size returns one row with a positive ratio
    rows = paired_pass(200_000, 1, n_accounts=50_000, chunk=100_000, k=3, r0=7)
    check("paired_pass with r0 runs once and order follows r0",
          len(rows) == 1 and rows[0]["first"] == "reweight" and rows[0]["ratio_stream"] > 0,
          f"first={rows[0]['first']} ratio={rows[0]['ratio_stream']:.3f}")
    print("  all self-tests pass" if ok else "  SELF-TESTS FAILED")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--events", type=float, default=1e8)
    ap.add_argument("--reps", type=int, default=10)
    ap.add_argument("--ks", default="1,3,5,10")
    ap.add_argument("--out", default="KSWEEP10_RAW.json")
    a = ap.parse_args()
    if a.test:
        sys.exit(0 if self_tests() else 1)

    ks = [int(x) for x in a.ks.split(",")]
    n = int(a.events)
    print(f"machine {platform.processor() or platform.machine()} · {platform.system()} "
          f"{platform.release()} · Python {platform.python_version()} · numpy {np.__version__}")
    print(f"events {n:,} · reps {a.reps} · ks {ks} · seed {SEED}", flush=True)
    raw = {k: [] for k in ks}
    t_start = time.time()
    for rep in range(a.reps):
        order = ks[rep % len(ks):] + ks[:rep % len(ks)]       # rotate k order per round
        for k in order:
            row = paired_pass(n, 1, k=k, r0=rep)[0]
            raw[k].append(row)
            print(f"  round {rep} k={k:<2} ({row['first']} first) check {row['check_s']:.2f}s "
                  f"reweight {row['reweight_s']:.2f}s ratio {row['ratio_stream']:.4f}  "
                  f"[{time.time() - t_start:.0f}s]", flush=True)
        # save after every round so a killed run leaves data
        Path(a.out).write_text(json.dumps(raw))
    print()

    table = {k: np.array([r["ratio_stream"] for r in raw[k]]) for k in ks}
    print("RATIO, eight streaming checks, per k (10 repeats)")
    print(f"{'k':>3} {'median':>8} {'P10':>8} {'P90':>8} {'min':>8} {'max':>8} "
          f"{'check s':>9} {'reweight s':>11}")
    for k in ks:
        r = table[k]
        cs = np.median([x["check_s"] for x in raw[k]])
        rs = np.median([x["reweight_s"] for x in raw[k]])
        print(f"{k:>3} {np.median(r):>8.4f} {pct(r, 10):>8.4f} {pct(r, 90):>8.4f} "
              f"{r.min():>8.4f} {r.max():>8.4f} {cs:>9.2f} {rs:>11.2f}")
    med = [float(np.median(table[k])) for k in ks]
    ai, bi, miss = line_miss(ks, med)
    print(f"\nline through the four medians: ratio = {ai:.4f} + {bi:.4f} * k")
    print(f"k=3 median {np.median(table[3]):.4f}; line at 3 {ai + 3 * bi:.4f}; "
          f"MISS (median) = {miss:+.4f}")
    # per-round miss: each round has its own four points and its own line
    per_round = np.array([line_miss(ks, [table[k][i] for k in ks])[2] for i in range(a.reps)])
    print(f"per-round miss ({a.reps} rounds): median {np.median(per_round):+.4f}  "
          f"P10 {pct(per_round, 10):+.4f}  P90 {pct(per_round, 90):+.4f}  "
          f"min {per_round.min():+.4f}  max {per_round.max():+.4f}")
    bs = bootstrap_miss(table, ks)
    print(f"bootstrap 95% interval of the median miss ({BOOT:,} resamples): "
          f"[{pct(bs, 2.5):+.4f}, {pct(bs, 97.5):+.4f}]")
    # leave-3-out: predict k=3 from the other three points
    ks3 = [k for k in ks if k != 3]
    b3, a3 = np.polyfit(ks3, [np.median(table[k]) for k in ks3], 1)
    print(f"leave-3-out line: {a3:.4f} + {b3:.4f} * k; predicts k=3 at {a3 + 3 * b3:.4f}; "
          f"miss {np.median(table[3]) - (a3 + 3 * b3):+.4f}")
    t3 = table[3]
    print(f"k=3 ratio interval: median {np.median(t3):.4f}, P10-P90 "
          f"[{pct(t3, 10):.4f}, {pct(t3, 90):.4f}], min-max [{t3.min():.4f}, {t3.max():.4f}]")
    print(f"0.018 inside per-round miss min-max: {per_round.min() <= 0.018 <= per_round.max()}; "
          f"inside bootstrap 95%: {pct(bs, 2.5) <= 0.018 <= pct(bs, 97.5)}; "
          f"0 inside bootstrap 95%: {pct(bs, 2.5) <= 0 <= pct(bs, 97.5)}")


if __name__ == "__main__":
    main()
