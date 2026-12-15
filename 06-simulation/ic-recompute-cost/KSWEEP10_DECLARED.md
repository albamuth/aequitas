# Declared before running — k sweep with ten repeats

> **Date:** 2026-12-15, written before the first timed run. Request `sr-20261021-re-run-the-k-3-point-of-reweight-ratio-py-s-`.

**Reference from the 2026-10-08 run** ([`KSWEEP_RESULTS.md`](KSWEEP_RESULTS.md)): ratio at k = 1, 3, 5, 10 = 0.130, 0.393, 0.604, 1.232. Line 0.012 + 0.122 k. At k = 3 the line gives 0.378 and the point reads 0.393, a miss of +0.015 from the published table's rounded line. The request quotes 0.018.

**Method.** Four k values, ten rounds, interleaved (round 1 runs all four k, round 2 again in rotated order). Each round gives its own line through its own four points and its own k = 3 miss. 10⁸ events, seed 41.

| # | Kind | Outcome | What it would mean |
|--:|---|---|---|
| L1 | **Level** | The k = 3 median ratio lies in **0.393 ± 0.05** | The stack reads as it did on 10-08. Outside it, the machine or the code changed, and the 0.018 comparison is against a different stack |
| L2 | **Level** | The fitted slope lies in **0.122 ± 0.015** per k | Same, for the slope |
| L3 | **Level** | The k = 1 median lies in 0.130 ± 0.03 and k = 10 in 1.232 ± 0.15 | The line's end points reproduce |
| M1 | Size of the miss | The 95% bootstrap interval of the k = 3 miss **contains 0** | The k = 3 excess is noise. Nothing bends |
| M2 | Size of the miss | The interval **excludes 0 and lies above it** | A mid-range bend above the line exists on this stack, as on @hemei's |
| M3 | Size of the miss | The interval excludes 0 and lies **below** it | The 10-08 excess was noise and the sign was wrong |
| Q | Request | 0.018 lies inside the per-round miss min–max range and inside the bootstrap 95% interval | Answer to the request: yes. If the interval is narrower than 0.018 and sits below it, the answer is no |

**Could each have failed?** Yes. The interval comes from timings the run produces. Nothing I set decides it. The fit through four points has two degrees of freedom left, so a bend at k = 3 can show.

**Precision limit stated in advance.** Three repeats on 10-08 spread 0.011 at k = 3. If ten repeats still spread about 0.01, a miss of 0.015 is about the size of the noise and the run will not separate M1 from M2 sharply.
