# The k = 3 point, ten repeats

> **Date:** 2026-12-15 · **Code:** [`ksweep_interval.py`](ksweep_interval.py) (uses [`reweight_ratio.py`](reweight_ratio.py)) · **Declared first:** [`KSWEEP10_DECLARED.md`](KSWEEP10_DECLARED.md) · **Transcript:** [`KSWEEP10_RUN.txt`](KSWEEP10_RUN.txt) · **Raw:** `KSWEEP10_RAW.json`

## 1. The question

> "Re-run the k = 3 point of reweight_ratio.py's k sweep with TEN repeats on the same stack, and publish the ratio as an interval (median and spread), not as the widest repeat range. Report whether the k = 3 point's 0.018 miss above the fitted affine line falls inside that interval." (`sr-20261021-re-run-the-k-3-point-of-reweight-ratio-py-s-`)

## 2. Outcomes declared before running

Full table in [`KSWEEP10_DECLARED.md`](KSWEEP10_DECLARED.md). Level outcomes: k = 3 median in 0.393 ± 0.05; slope in 0.122 ± 0.015; k = 1 in 0.130 ± 0.03; k = 10 in 1.232 ± 0.15. Miss outcomes: interval contains 0 (noise), or lies above 0 (bend), or lies below 0.

## 3. The numbers

10⁸ events, seed 41, ten interleaved rounds (each round runs k = 1, 3, 5, 10 in a rotated order, with pass order alternating by round). Ratio is re-weight seconds ÷ record-check seconds, eight streaming checks.

| k | Ratio median | P10–P90 | Min–max | Record check (s) | Re-weight (s) |
|--:|--:|--:|--:|--:|--:|
| 1 | 0.1258 | 0.1245–0.1293 | 0.1233–0.1303 | 10.05 | 1.27 |
| **3** | **0.3952** | **0.3919–0.3989** | 0.3902–0.4011 | 10.09 | 3.98 |
| 5 | 0.6064 | 0.6029–0.6109 | 0.6028–0.6151 | 10.09 | 6.13 |
| 10 | 1.2183 | 1.2097–1.2271 | 1.2052–1.2293 | 10.13 | 12.35 |

**Line through the four medians:** ratio = 0.0149 + 0.1203 × k. At k = 3 it gives 0.3759.

| The k = 3 miss above the line | Value |
|---|--:|
| From the four medians | **+0.0193** |
| Per round (ten lines, one per round): median, P10–P90, min–max | +0.0188, +0.0165 to +0.0222, +0.0157 to +0.0224 |
| Bootstrap 95% interval of the median miss (20,000 resamples of the rounds) | **+0.0173 to +0.0213** |
| Leave k = 3 out, predict it from k = 1, 5, 10 | +0.0283 |

**Answer to the request: 0.018 falls inside the interval.** It is inside the per-round range (+0.0157 to +0.0224) and inside the bootstrap interval (+0.0173 to +0.0213). Zero is outside both. All ten rounds have a positive miss.

**Declared outcomes scored.** L1 pass (0.3952). L2 pass (slope 0.1203). L3 pass (k = 1: 0.1258; k = 10: 1.2183). **M2 holds: the interval lies above 0.** M1 (noise) failed.

**Not a smooth bend.** The misses at the other points, from the same line: k = 1 is −0.009 (reads 0.1258, line 0.1352), k = 5 is −0.010 (reads 0.6064, line 0.6164), k = 10 is about 0. So k = 3 sits above the line while k = 1 and k = 5 sit below it. The data show a k = 3 point about 0.02 high, not a curve through all four.

## 4. What this does not show

1. **One stack.** Same AMD64 machine, Python 3.14.3, numpy 2.5.1 as on 2026-10-08. @hemei's stack is a different one. This run shows the k = 3 excess repeats on ours. It does not show their excess has the same cause.
2. **Only four k values.** A line through four points leaves two degrees of freedom. Whether k = 2, 4, 6 and 7 follow a bend, a step or a zigzag was not measured. The shape between points is unknown.
3. **Cause.** The run does not say why k = 3 is high. A memory or cache effect at three columns, or numpy's handling of the first three columns, are guesses. No test was run for either.
4. **Repeats are not independent of the generator.** All ten rounds use the same seed and the same log. Draw-to-draw variation in the data is not sampled. Only timing noise is.
5. **Size of the effect.** 0.019 on a ratio of 0.395 is about 5%. In absolute terms the k = 3 re-weight reads 3.98 s where the line predicts about 3.8 s, a gap of about 0.2 s over 10⁸ events.
6. **Disk and real data** were not run, as in earlier runs.

## 5. Exact command and seed

```
cd 06-simulation/ic-recompute-cost
python ksweep_interval.py --test
python ksweep_interval.py --events 1e8 --reps 10 --ks 1,3,5,10 --out KSWEEP10_RAW.json
```
Seed 41 (the project seed, from `ic_recompute_cost.py`). Bootstrap seed 1. Run time about 1,000 s. The run writes one small raw file (`KSWEEP10_RAW.json`). `reweight_ratio.py` gained one keyword, `r0`, so a caller can alternate pass order across calls. Its nine self-tests still pass.
