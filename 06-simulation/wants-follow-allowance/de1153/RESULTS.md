# Wants follow allowance — German arm re-run at 1,153 h/yr

> **Date:** 2026-12-10 · **Code:** [`../rerun_de1153.py`](../rerun_de1153.py) (adds method `DE1153` to [`../wants_follow_allowance.py`](../wants_follow_allowance.py)) · **Full 100-cell table:** [`../RUN_DE1153.txt`](../RUN_DE1153.txt) · **Declared first:** [`../DECLARED_DE1153.md`](../DECLARED_DE1153.md) · The original run's [`../RESULTS.md`](../RESULTS.md) is left untouched, so its hash still opens.

## 1. The question (request `sr-20261208-re-run-the-german-arm-of-wants-follow-allowa`)

> Re-run the German arm of wants-follow-allowance at the every-payer anchor of 1,153 h/yr (0.836 of the US 1,380 h; anchor-peers/RESULTS.md), not 883 h. Same population, rho = 1.0, F = 2, 3.78, 6, 10, 14, the same m and k grid and the Q1B cap. Report the German output, wants and ratio per cell beside the 2026-12-05 figures, and say which ceiling binds. Declare before running: at F = 10, m = 0.35, k = 0.83 the German ratio is near 0.67, because the Q1B cap binds and one unit takes 907 x 1,153 / 883 = 1,184 h.

## 2. Outcomes declared before running, and what happened

| # | Kind | Declared | Result | |
|---|---|---|---|---|
| D1 | **level** | F = 10, m = 0.35, k = 0.83: ratio 0.64 – 0.70, Q1B cap binds | 60,884 ÷ 91,160 = **0.668**, cap binds (new work cut back to 1,202 h/head) | **held** |
| D2 | **level** | one unit at the top fifth's mix takes 1,184 h ± 2 | **1,184.5 h** (883 h run: 907.2) | **held** |
| D3 | change | 1,153 h ratio below the 883 h ratio wherever the cap binds with m > 0, k ≥ 0.5 | every one of the cap-binding cells is lower, by 0.157 – 0.204 at k ≥ 0.83 | **held** |
| D4 | **level** | controls (wants fixed, m = 0, k = 0): ratio 1.000 | 66,407 ÷ 66,407 = **1.000**, neither ceiling binds | **held** |
| D5 | change | 1,153 h wants below 883 h wants at low F | F = 2: 81,355 vs 84,655; F = 3.78: 88,746 vs 91,160; F ≥ 6 both 91,160 | **held** |

D1 and D2 are close to the same arithmetic (cap = 1,202 × 60,000 ÷ hours per unit), so D1 mostly checks that the code wiring matches the hand sum. D4 and D5 are checks of the model with a different input, and they could have failed.

## 3. The numbers

One unit = a median lifestyle. N = 60,000, seed 7, ρ = 1.0. Baseline wants today 66,407 units. **Energy-and-materials ceiling R_phys: 883 h run 88,216 units; 1,153 h run 67,559 units** (0.85 × 1,380 ÷ 1,153 × baseline wants). Quota from hours: the Q1B cap lets total work reach 1,202 h/head = 72.12 M hours, which is **79,501 units at 883 h and 60,884 units at 1,153 h** at the top fifth's mix (907.2 h and 1,184.5 h per unit).

**A. Declared cell row, m = 0.35, k = 0.83** (output and wants in units; ratio = output ÷ wants)

| F | wants 883 | out 883 | ratio 883 | wants 1,153 | out 1,153 | **ratio 1,153** | binds 1,153 | work + new h/head, 1,153 |
|--:|--:|--:|--:|--:|--:|--:|---|---|
| 2 | 84,655 | 79,702 | 0.941 | 81,355 | 61,882 | **0.761** | labour (cap) | 1,215 + 0 |
| 3.78 | 91,160 | 79,501 | 0.872 | 88,746 | 60,879 | **0.686** | labour (cap) | 1,073 + 129 |
| 6 | 91,160 | 79,501 | 0.872 | 91,160 | 60,884 | **0.668** | labour (cap) | 836 + 366 |
| 10 | 91,160 | 79,501 | 0.872 | 91,160 | 60,884 | **0.668** | labour (cap) | 514 + 688 |
| 14 | 91,160 | 77,973 | 0.855 | 91,160 | 60,884 | **0.668** | labour (cap) | 263 + 939 |

"Labour (cap)" = the labour ceiling binds, and it is the Q1B cap on new work that sets it. Everything at ratio 0.668 is the cap, not behaviour. At F = 2 total work is 1,215 h/head, above the 1,202 cap, so the cap stops any new work.

**B. Wants follow allowance only (m = 0, k = 0): the physical ceiling binds in every row.**

| F | wants 883 | out 883 | ratio 883 | wants 1,153 | out 1,153 | ratio 1,153 |
|--:|--:|--:|--:|--:|--:|--:|
| 2 | 84,655 | 84,577 | 0.999 (none) | 81,355 | 67,559 | 0.830 |
| 3.78 | 91,160 | 88,216 | 0.968 | 88,746 | 67,559 | 0.761 |
| 6, 10, 14 | 91,160 | 88,216 | 0.968 | 91,160 | 67,559 | 0.741 |

At 1,153 h the physical ceiling (67,559 units) is below the wants at every F, so wants are never met even with nobody cutting work.

**C. m × k at F = 10, ratio, 1,153 h (883 h in brackets)**

| | k = 0 | k = 0.5 | k = 0.83 | k = 1 |
|--|--:|--:|--:|--:|
| m = 0 | 0.741 (0.968) | 0.741 (0.968) | 0.741 (0.968) | 0.741 (0.968) |
| m = 0.2 | 0.493 (0.606) | 0.668 (0.803) | 0.668 (0.872) | 0.668 (0.872) |
| m = 0.35 | 0.285 (0.315) | 0.643 (0.658) | 0.668 (0.872) | 0.668 (0.872) |
| m = 0.5 | 0.106 (0.085) | 0.553 (0.542) | 0.668 (0.844) | 0.668 (0.872) |

Where a cell is not capped (k ≤ 0.5 at high m) the two methods are within 0.03 of each other and the 1,153 h figure is sometimes higher (m = 0.5, k = 0: 0.106 vs 0.085): when almost nobody works, the physical ceiling is not the limit and the extra hours a unit takes change little. **The 0.20 drop is a cap effect only.** All 100 cells for both methods are in `RUN_DE1153.txt`.

**D. Sensitivities at F = 10, m = 0.35, k = 0.83, 1,153 h:** declared 0.668 (cap); no Q1B cap **0.741, and the physical ceiling then binds** (67,559 units); allowance recomputed on reduced work 0.668; wants fixed (no follow) 58,933 ÷ 66,407 = 0.887. 883 h for comparison: 0.872, 0.884, 0.872, 0.895.

**E. Essentials fill** at the declared cell, F = 10 (output ÷ demand over food, housing, apparel, transport, health): **1,153 h 0.671** (883 h: 0.873; US 0.501).

**Which ceiling binds.** At 883 h neither the cap (79,501) nor the physical ceiling (88,216) had far to go, and the cap decided every high-k cell. At 1,153 h **both ceilings sit lower and close together: the Q1B labour cap at 60,884 units, the physical ceiling at 67,559 units.** The cap binds at every k ≥ 0.83 and m > 0 cell; the physical ceiling binds whenever work is not reduced (m = 0, and the no-cap sensitivity).

## 4. What this does not show

1. **The 0.668 is the Q1B band's upper edge divided by hours per unit, not behaviour.** A different band edge (595 – 1,202 is the stated range) moves it directly. At the edge, the result says nothing about m and k.
2. **Hours per category are borrowed.** The German run uses US per-bucket intensities and German mixes and sizes, rescaled so a middle-fifth lifestyle takes 1,153 h. A mix effect of 6% (the 883 h run's) is carried unchanged. A German-specific intensity table would move the 1,184 h.
3. **1,153 h counts every payer and is a ratio-based figure.** It is 0.836 × the US 1,380 h, built from peer ratios in `anchor-peers/RESULTS.md`; it is not a measured German embodied-labour figure. The physical ceiling follows it (R_phys = 0.85 × 1,380 ÷ 1,153 × baseline wants), so this run assumes the German method's materials and energy are the same multiple of today's wants as the US's. A real German energy ceiling is not tested.
4. **Wants stop at the top fifth, and m and k come from the request, not from data** (as in the 2026-12-05 run). The F ≥ 6 rows have the same wants by construction.
5. **The US rows are not touched**, and this run does not re-test them.
6. **One population, one seed (7).** The grid is deterministic. No spread across seeds is reported, so the ± on D2 (1,184.5 vs hand figure 1,184.3) is rounding, not sampling.

## 5. Re-run

```
python 06-simulation/wants-follow-allowance/rerun_de1153.py --test    # 8 self-tests
python 06-simulation/wants-follow-allowance/rerun_de1153.py           # writes RUN_DE1153.txt
```
Seed 7 (`stable_band.RNG_SEED`), N = 60,000, deterministic, about 1 minute.
