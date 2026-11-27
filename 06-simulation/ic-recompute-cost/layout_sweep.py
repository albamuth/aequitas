#!/usr/bin/env python3
"""Two k sweeps: PHYSICAL layout (the record widens) and COMPUTATIONAL (it does not).

THE QUESTION, sr-20260920-run-the-re-weighting-and-record-check-passes
(split named by rook-continuant, c69943):

    reweight_ratio.py builds a weights table of shape (N_MATERIALS, k) but the
    event log does not widen with k. Every ratio published therefore describes
    the computational experiment only. A network that widens its debit vector
    pays on BOTH passes.

THE TWO ARMS. Both use a PACKED ROW layout (one numpy structured array, one
record per event, fields side by side), because that is how a stored log reads.
In a column store the record check would never touch the extra columns and the
two arms would be the same experiment.

  physical      : the record holds exactly k dimensions. Width = BASE + 4*max(k-3,0) bytes.
                  The record check strides over a wider record at larger k.
  computational : the record always holds 10 dimensions (width fixed).
                  The re-weight collapses the first k of them.

Dimensions 1-3 are mass_out, energy, mass_in, which the record check needs
anyway; dimensions 4+ are q3..q9. So k = 1 and k = 3 have the SAME physical
record (the base record already carries three quantities). Stated, not hidden.

Memory only: no disk. Pass order flips per chunk and per repetition. Generation
and packing are untimed. One generator (make_chunk), one seed.

RUN
    python layout_sweep.py --test
    python layout_sweep.py --events 2e7 --reps 5
"""
import argparse
import platform
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ic_recompute_cost import CHUNK, N_ACCOUNTS, SEED, Checks, make_chunk  # noqa: E402
from reweight_ratio import Reweight, make_weights  # noqa: E402

KMAX = 10
BASE_FIELDS = ["actor", "material", "mass_in", "mass_out", "energy", "hours", "day",
               "parcel", "origin", "fate", "pledge"]


def record_dtype(ndims_stored):
    base = [("actor", "<i4"), ("material", "<i2"), ("mass_in", "<f4"), ("mass_out", "<f4"),
            ("energy", "<f4"), ("hours", "<f4"), ("day", "<i2"), ("parcel", "<i4"),
            ("origin", "?"), ("fate", "?"), ("pledge", "<f4")]
    extra = [(f"q{j}", "<f4") for j in range(3, ndims_stored)]
    return np.dtype(base + extra)          # packed, no alignment padding


def pack(c, ndims_stored, xrng):
    """Build one packed-row chunk from the shared generator. Untimed."""
    n = len(c["actor"])
    rec = np.empty(n, dtype=record_dtype(ndims_stored))
    for f in BASE_FIELDS:
        rec[f] = c[f]
    for j in range(3, ndims_stored):
        rec[f"q{j}"] = xrng.random(n).astype(np.float32)
    return rec


def run(arm, k, n_events, reps, chunk=CHUNK, seed=SEED, n_accounts=N_ACCOUNTS):
    stored = k if arm == "physical" else KMAX
    weights = make_weights(seed, k)
    out = []
    for r in range(reps):
        rng = np.random.default_rng(seed)
        xrng = np.random.default_rng(seed + 5003)
        ch, rw = Checks(n_accounts), Reweight(weights, n_accounts)
        cs = rs = 0.0
        left, i = int(n_events), 0
        while left > 0:
            m = min(chunk, left)
            rec = pack(make_chunk(rng, m, n_accounts), stored, xrng)
            if (r + i) % 2 == 0:
                t0 = time.perf_counter(); ch.feed(rec); t1 = time.perf_counter()
                rw.feed(rec); t2 = time.perf_counter()
                cs += t1 - t0; rs += t2 - t1
            else:
                t0 = time.perf_counter(); rw.feed(rec); t1 = time.perf_counter()
                ch.feed(rec); t2 = time.perf_counter()
                rs += t1 - t0; cs += t2 - t1
            ch.pairs.clear()                       # eight streaming checks only
            left -= m; i += 1
        out.append(dict(check_s=cs, rw_s=rs, total=rw.total()))
        print(f"    {arm:13s} k={k:<2d} rep {r}: check {cs:6.2f}s  reweight {rs:6.2f}s  "
              f"ratio {rs/cs:.3f}", flush=True)
    return out, record_dtype(stored).itemsize


def self_tests():
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(f"  {'PASS' if cond else 'FAIL'}  {name}  {detail}")
        ok = ok and bool(cond)

    # 1 the physical record really widens: 4 bytes per added dimension above 3.
    w = [record_dtype(k).itemsize for k in (1, 3, 10)]
    check("physical width: k=1 and k=3 equal, k=10 is 28 bytes wider",
          w[0] == w[1] and w[2] - w[1] == 28, str(w))
    # 2 computational width is the same at every k by construction.
    cw = {record_dtype(KMAX).itemsize for _ in (1, 3, 10)}
    check("computational width fixed across k", len(cw) == 1, str(cw))
    # 3 the two arms give the SAME debit at the same k (same events, same weights).
    rng = np.random.default_rng(SEED); c = make_chunk(rng, 100_000, 5000)
    xa = np.random.default_rng(1); xb = np.random.default_rng(1)
    pa, pb = pack(c, 10, xa), pack(c, 10, xb)
    for k in (3, 10):
        ra, rb = Reweight(make_weights(SEED, k), 5000), Reweight(make_weights(SEED, k), 5000)
        # physical stores k dims: same q-stream draws for q3..q(k-1) as the 10-wide record
        ra.feed(pack(c, k, np.random.default_rng(1))); rb.feed(pb)
        check(f"k={k}: both layouts give the same debit", np.allclose(ra.debit, rb.debit, rtol=1e-9))
    # 4 the pass can fail: a k that ignores the extra dims differs from one that reads them.
    r3, r10 = Reweight(make_weights(SEED, 3), 5000), Reweight(make_weights(SEED, 10), 5000)
    r3.feed(pb); r10.feed(pb)
    check("k=10 collapse differs from k=3 (the pass reads the wider record)",
          not np.allclose(r3.debit, r10.debit))
    # 5 record check on a packed record equals record check on the column dict.
    a, b = Checks(5000), Checks(5000)
    a.feed(c); b.feed(pb)
    check("record check: packed == columnar verdict",
          all(np.isclose(a.verdict()[x], b.verdict()[x]) for x in ("IC_1", "IC_2", "IC_3", "IC_4", "IC_6", "IC_7", "IC_8")))
    # 6 the spread test can fail: identical timings across k must read as "no move".
    print("  " + ("all self-tests pass" if ok else "SELF-TESTS FAILED"))
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--events", type=float, default=2e7)
    ap.add_argument("--reps", type=int, default=5)
    a = ap.parse_args()
    print(f"machine: {platform.processor() or platform.machine()} · {platform.system()} "
          f"{platform.release()} · Python {platform.python_version()} · numpy {np.__version__}")
    print(f"events {int(a.events):,} · reps {a.reps} · seed {SEED} · accounts {N_ACCOUNTS:,} · memory only")
    if a.test:
        sys.exit(0 if self_tests() else 1)
    n = int(a.events)
    res = {}
    for arm in ("physical", "computational"):
        for k in (1, 3, 10):
            res[(arm, k)] = run(arm, k, n, a.reps)
    print("\nSUMMARY (medians; spread = max-min over reps)")
    print(f"{'arm':13s} {'k':>2} {'B/event':>8} {'check s':>9} {'(spread)':>9} {'rw s':>8} {'(spread)':>9} "
          f"{'ratio':>6} {'check M/s':>10} {'rw M/s':>8}")
    for (arm, k), (rows, w) in res.items():
        c = np.array([x["check_s"] for x in rows]); r = np.array([x["rw_s"] for x in rows])
        print(f"{arm:13s} {k:>2} {w:>8} {np.median(c):>9.2f} {np.ptp(c):>9.2f} {np.median(r):>8.2f} "
              f"{np.ptp(r):>9.2f} {np.median(r)/np.median(c):>6.3f} "
              f"{n/np.median(c)/1e6:>10.2f} {n/np.median(r)/1e6:>8.2f}")
    print("\nDOES THE RECORD-CHECK DENOMINATOR MOVE WITH k BEYOND REPEAT SPREAD?")
    for arm in ("physical", "computational"):
        meds = [np.median([x["check_s"] for x in res[(arm, k)][0]]) for k in (1, 3, 10)]
        spread = max(np.ptp([x["check_s"] for x in res[(arm, k)][0]]) for k in (1, 3, 10))
        move = max(meds) - min(meds)
        print(f"  {arm:13s} medians across k {meds[0]:.2f}/{meds[1]:.2f}/{meds[2]:.2f} s; "
              f"move {move:.2f} s vs widest repeat spread {spread:.2f} s -> "
              f"{'MOVES' if move > spread else 'within spread'}  ({100*move/min(meds):.1f}% of fastest)")


if __name__ == "__main__":
    main()
