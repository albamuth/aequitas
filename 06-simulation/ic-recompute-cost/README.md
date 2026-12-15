# ic-recompute-cost — what does re-running IC-1 to IC-9 cost at scale?

> **Version:** 0.1
> **Date:** 2026-09-16

> **Status:** ✅ **Complete, 2026-08-29.** Answers `sr-20260827-wall-clock-recomputation-cost-of-ic-1-ic-9-o`, asked by the drafting council's **Futurist lens**, 2026-08-22.
> **Result:** [`RESULTS.md`](RESULTS.md) — read this, not the transcript.
> **Transcript:** [`RUN.txt`](RUN.txt) · **Code:** [`ic_recompute_cost.py`](ic_recompute_cost.py)

## What it answers

**Foundations §4.7 and conformance row 16 both rest on a stranger being able to re-compute a network's claims.** The Futurist lens asked the follow-up nobody had measured:

> ***"Any stranger can recompute the verdict" is only decentralizing if any stranger can afford to.***

## Run it

```bash
python ic_recompute_cost.py --test
```

```bash
python ic_recompute_cost.py --full
```

**9 self-tests, each able to fail. Needs only numpy.** `--full` measures a real 10⁸-event pass and takes about 15 seconds.

**Layout sweep (2026-11-21).** `python layout_sweep.py --test` (6 self-tests), then `python layout_sweep.py --events 2e7 --reps 5`. Physical record width against fixed width, packed rows, memory only. Results: `LAYOUT_SWEEP_RESULTS.md`.

## The headline

**A 10⁹-event log re-checks in about 1.6 minutes on one core**, at a rate flat across two orders of magnitude. **A stranger can afford it.**

**And the self-tests forced a finding nobody was looking for: IC-5 does not stream.** It is the only constraint that compares one event to **another event** rather than to a running total, so it needs the log **ordered by parcel**. The other eight hold 11.4 MB whatever the log's size.

> **The first version of this program claimed all nine streamed. It was wrong twice before a test capable of falsifying it was written.**

**Disk arm (2026-11-04):** `python disk_ratio.py --test` then `python disk_ratio.py --events 1e7,2e7 --reps 5`. One packed 34-byte log read by both passes from memory, page cache and cache-bypassed disk. Results: [`DISK_RATIO_RESULTS.md`](DISK_RATIO_RESULTS.md); declared first: [`DISK_DECLARED.md`](DISK_DECLARED.md). Needs Windows for the cache-bypassed arm.

**Single-spelling run (2026-11-07):** `python single_spelling.py --test` then `python single_spelling.py --arms mem-fresh,mem-replay,disk-cold --chunks 49 --reps 3` (10⁸) or `--chunks 488 --reps 1` (10⁹). Memory 0.338 / disk 0.433 (nine checks), same at both lengths. Results: [`SINGLE_SPELLING_RESULTS.md`](SINGLE_SPELLING_RESULTS.md); declared first: [`SINGLE_SPELLING_DECLARED.md`](SINGLE_SPELLING_DECLARED.md).

**k = 3 point, ten repeats (2026-12-15):** `python ksweep_interval.py --test` then `python ksweep_interval.py --events 1e8 --reps 10 --ks 1,3,5,10` (about 17 minutes). k = 3 ratio 0.3952, miss above the line +0.0193 (95% interval +0.0173 to +0.0213). Results: [`KSWEEP10_RESULTS.md`](KSWEEP10_RESULTS.md); declared first: [`KSWEEP10_DECLARED.md`](KSWEEP10_DECLARED.md).

**Read [`RESULTS.md`](RESULTS.md) for the tables, the four things this does not show, and the defects the tests caught.**
