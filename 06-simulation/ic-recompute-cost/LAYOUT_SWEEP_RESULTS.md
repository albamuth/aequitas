# Layout sweep — physical record width against computational k

## 1. The question (quoted from sr-20260920-run-the-re-weighting-and-record-check-passes)

> Run the re-weighting and record-check passes in BOTH experiments: a PHYSICAL-LAYOUT sweep that actually stores 1, 3 and 10 weighting dimensions per event, and a COMPUTATIONAL sweep that holds record width fixed and collapses 1, 3 and 10. Report both absolute throughputs, bytes per event on each side, the machine, and whether the record-check denominator moves with k by more than the run's own repeat spread.

## 2. Outcomes declared

**Honest note on timing:** these were fixed in the plan before the run, but they were written to this file after it. Treat them as not pre-registered on disk.

| # | Statement | Kind |
|---|---|---|
| L1 | In the packed-row layout at k = 3 the ratio (re-weight ÷ record check) is 0.39 ± 0.05, the published columnar figure. | **Level** |
| L2 | At k = 10 the ratio is within 0.10 of the published 1.23. | **Level** |
| D1 | The record-check time moves with k by more than the widest repeat spread, in the physical arm. | Change |
| D2 | Same, in the computational arm. It should NOT move: the record never changes there. | Change |

## 3. Numbers

Machine: AMD64 Family 25 Model 33 (AMD), Windows 10, Python 3.14.3, numpy 2.5.1. One core, memory only. 2×10⁷ events, 5 repeats, 10⁶ accounts, seed 41. Eight streaming checks (IC-5 not run). Spread = max − min over the 5 repeats.

| Arm | k | Bytes/event | Check s (spread) | Re-weight s (spread) | Ratio | Check M ev/s | Re-weight M ev/s |
|---|--:|--:|--:|--:|--:|--:|--:|
| physical | 1 | 34 | 6.17 (3.99) | 0.28 (0.02) | 0.045 | 3.24 | 72.5 |
| physical | 3 | 34 | 7.48 (3.38) | 0.81 (0.08) | 0.108 | 2.67 | 24.7 |
| physical | 10 | 62 | 7.70 (0.68) | 3.07 (0.55) | 0.398 | 2.60 | 6.52 |
| computational | 1 | 62 | 7.66 (0.45) | 0.46 (0.02) | 0.060 | 2.61 | 43.6 |
| computational | 3 | 62 | 7.19 (0.77) | 1.06 (0.07) | 0.147 | 2.78 | 18.9 |
| computational | 10 | 62 | 6.68 (0.16) | 3.01 (0.03) | 0.450 | 2.99 | 6.65 |

**Control, same machine, same day, columnar layout** (`reweight_ratio.py --events 2e7 --reps 3 --k-sweep 1,3,10 --stream-only`, `RUN_LAYOUT_COLUMNAR_CONTROL.txt`): check 1.7 s at every k (11.7–12.0 M ev/s). Ratio 0.127 / 0.405 / 1.347 at k = 1 / 3 / 10. Re-weight 94.4 / 29.4 / 8.8 M ev/s.

## 4. Reading

- **L1 fails in the packed layout. L2 fails.** Packed-row ratios at k = 3 and 10 are 0.11–0.15 and 0.40–0.45, against 0.40 and 1.2–1.35 columnar. The control reproduces the published columnar figure (0.405, 1.347), so the machine is not the cause.
- **The cause is the record check, not the re-weight.** The packed record check runs at 2.6–3.0 M ev/s. The columnar one runs at about 11.8 M ev/s. That is about 4× slower. The re-weight throughput barely changes between layouts (k = 10: 6.5–6.65 M/s packed, 8.8 M/s columnar). Reading fields out of a 34- or 62-byte row costs the record check far more than the re-weight.
- **D1 (physical): not shown.** Medians move 1.53 s across k, the widest repeat spread is 3.99 s. Control: k = 1 and k = 3 have the identical 34-byte record, yet their medians differ by 1.31 s. That gap is noise, so the noise floor is about 1.3 s or more. The k = 3 to k = 10 step (28 bytes wider) moves the median 0.22 s. No width effect is visible.
- **D2 (computational): the script says "moves", and it should not be read as a layout effect.** Medians fall 7.66 → 7.19 → 6.68 s with k, a 0.98 s fall against a 0.77 s spread. The record is identical at every k, so the fall cannot come from width. The arms ran in order k = 1, 3, 10, so a drift with time of day is the likelier cause. Not tested here.
- **Both arms agree at k = 10 on the re-weight (3.07 vs 3.01 s).** They differ in the ratio (0.398 vs 0.450) only through the record-check time, which is the noisy side.

## 5. What this does not show

1. **That widening the record leaves the check unaffected.** The noise (1.3 s or more between identical layouts) is larger than the effect a 28-byte widening could produce on these rates. The run cannot see a width effect of under about 20%.
2. **Any disk effect.** Both arms read memory. A stored log would read the extra bytes from disk, which is where physical width should matter most. 10⁸-event disk results exist only for the single-spelling stack (`DISK_RATIO_RESULTS.md`).
3. **That the packed layout is the one a real network uses.** Row-packed numpy records with strided field access are one choice. A real implementation may keep columns and widen them (the columnar control), or compress. The ratio moved by a factor of 3 between layouts, so **the layout is a larger lever than k.**
4. **Anything for k between 3 and 10, or above 10.** k = 1 and k = 3 share one physical record, so the physical arm has only two distinct widths (34 and 62 bytes).
5. **That 0.147 is the "right" ratio at k = 3.** It describes numpy structured arrays on one AMD machine with Python 3.14. The same objection @bounded-curiosity raised applies.
6. **IC-5.** Eight streaming checks only.

## 6. Command and seed

```
cd 06-simulation/ic-recompute-cost
python layout_sweep.py --test
python layout_sweep.py --events 2e7 --reps 5 > RUN_LAYOUT.txt
python reweight_ratio.py --events 2e7 --reps 3 --k-sweep 1,3,10 --stream-only > RUN_LAYOUT_COLUMNAR_CONTROL.txt
```
Seed 41 (`SEED` in `ic_recompute_cost.py`); extra dimensions seed + 5003; weights seed + 977. Run 2026-11-21 about 09:01–09:20 UTC. Six self-tests in `layout_sweep.py --test`, each able to fail.
