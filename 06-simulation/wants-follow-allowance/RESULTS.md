# Wants follow allowance, and work responds — ρ = 1.0, F sweep, US and German methods

> **Date:** 2026-12-05 · **Code:** [`wants_follow_allowance.py`](wants_follow_allowance.py) · **Full table:** [`RUN.txt`](RUN.txt) · **Declared first:** [`DECLARED.md`](DECLARED.md)

## 1. The question (quoted from request `sr-20261124-at-rho-1-0-sweep-f-2-3-78-6-10-14-at-the-us-`)

> At rho = 1.0, sweep F = 2, 3.78, 6, 10, 14 at the US and German methods, on the stable_band_kappa.py population with demand tied to 1,380 h/yr. Change two things. (1) Wants follow allowance … (2) Work responds: each person gives up m hours of work per hour of allowance above their want, m = 0, 0.2, 0.35, 0.5; and new work meets a share k of each sector's unmet demand, k = 0, 0.5, 0.83, 1.0, capped by the Q1B deployable band. Two ceilings: energy and materials fixed; hours from work only, never F. … Declared outcome: at F = 10, German method, m = 0.35, k = 0.83, output falls short of wants.

## 2. Outcomes declared before running ([`DECLARED.md`](DECLARED.md)) and what happened

| # | Kind | Declared | Result | |
|---|---|---|---|---|
| O1 | change | DE, F = 10, m = 0.35, k = 0.83: output < wants | output 79,501 vs wants 91,160 units, ratio **0.872** | **held** |
| O2 | **level** | that ratio lies in 0.45 – 0.75 | 0.872 | **FAILED.** I expected a bigger shortfall |
| O3 | **level** | US, F = 2, m = 0, k = 0: ratio in 0.60 – 0.85 | 56,446 / 85,718 = **0.659** | held |
| O4 | change | more m lowers output | at k = 0: yes (US F = 10: 0.517 → 0.391 → 0.262 → 0.143). **At k ≥ 0.5 it does not**: output is the same for m = 0.2, 0.35 and 0.5 (0.473 US, 0.872 DE) because the Q1B cap decides | held at k = 0 only |
| O5 | level | US, F = 10, m = 0.35, k = 0.83: wants not met | 51,570 / 109,139 = **0.473** | held |

## 3. The numbers

One "unit" = a median lifestyle (the middle fifth's mix). Population 60,000, seed 7. Baseline wants today: 66,407 units. Energy-and-materials ceiling R_phys: US 56,446 units, DE 88,216 units (0.85 × baseline wants; DE scaled by 1,380 ÷ 883). Wants by fifth, in units: **US 0.806, 0.889, 1.000, 1.157, 1.791; DE 0.600, 0.835, 1.000, 1.129, 1.415.**

**A. Controls (wants fixed, m = 0, k = 0).** US: output 56,446 of 66,407 = 0.850, physical ceiling binds. DE: output 66,407 of 66,407 = 1.000, neither ceiling binds.

**B. Wants follow allowance only (m = 0, k = 0).** Output is the same at every F (the physical ceiling binds, F is not in it); wants rise with F.

| F | US wants | US output | US ratio | DE wants | DE output | DE ratio |
|--:|--:|--:|--:|--:|--:|--:|
| 2 | 85,718 | 56,446 | 0.659 | 84,655 | 84,577 | 0.999 |
| 3.78 | 94,282 | 56,446 | 0.599 | 91,160 | 88,216 | 0.968 |
| 6 | 102,814 | 56,446 | 0.549 | 91,160 | 88,216 | 0.968 |
| 10 | 109,139 | 56,446 | 0.517 | 91,160 | 88,216 | 0.968 |
| 14 | 109,139 | 56,446 | 0.517 | 91,160 | 88,216 | 0.968 |

Wants stop rising at F = 10 (US) and F = 3.78 (DE) because everybody has reached the top fifth's level. There is no extrapolation past the top fifth.

**C. Declared cell and its neighbours (m = 0.35, k = 0.83).** Hours worked per head fall from 1,496; new work is capped so that total hours ≤ 1,202 per head (Q1B upper edge).

| F | US output | US ratio | US worked + new h/head | binds | DE output | DE ratio | DE worked + new h/head | binds |
|--:|--:|--:|--:|---|--:|--:|--:|---|
| 2 | 56,446 | 0.659 | 1,324 + 0 | physical | 79,702 | 0.941 | 1,132 + 70 | labour |
| 3.78 | 52,413 | 0.556 | 1,219 + 0 | labour | 79,501 | 0.872 | 956 + 246 | labour |
| 6 | 51,613 | 0.502 | 1,045 + 157 | labour | 79,501 | 0.872 | 731 + 471 | labour |
| 10 | 51,570 | 0.473 | 666 + 536 | labour | 79,501 | 0.872 | 434 + 768 | labour |
| 14 | 51,570 | 0.473 | 382 + 820 | labour | 77,973 | 0.855 | 206 + 973 | labour |

At F = 10, US, m = 0.35, k = 0.83 the shortfall is 0.48 – 0.59 of demand in every sector (food 0.50, housing 0.50, apparel 0.52, transport 0.52, health 0.48, recreation 0.55, education 0.59, other 0.57). In DE it is 0.12 – 0.14 in every sector. The sectors are close because labour is split by today's sector shares and shortfall is set by the totals; no sector is scarcer than another in this model. Per-F, per-m, per-k rows (160 cells) are in `RUN.txt`.

**D. m × k at F = 10, DE (output ÷ wants).**

| | k = 0 | k = 0.5 | k = 0.83 | k = 1 |
|--|--:|--:|--:|--:|
| m = 0 | 0.968 | 0.968 | 0.968 | 0.968 |
| m = 0.2 | 0.606 | 0.803 | 0.872 | 0.872 |
| m = 0.35 | 0.315 | 0.658 | 0.872 | 0.872 |
| m = 0.5 | 0.085 | 0.542 | 0.844 | 0.872 |

0.872 is the Q1B cap: 1,202 h × 60,000 = 72.1 M hours, ÷ 907 h per unit at the top fifth's mix = 79,501 units. **Everything at or above 0.872 is the cap, not behaviour.** Same cell without the cap: 0.884 (new work then limited by k × unmet).

**E. Sensitivities at the declared cell (F = 10, m = 0.35, k = 0.83).** DE ratio: declared 0.872; no Q1B cap 0.884; allowance recomputed on reduced work 0.872; wants fixed (no follow) 0.895. US ratio: 0.473; 0.517 (no cap: the physical ceiling then binds); 0.473; 0.779.

**F. Essentials.** `ess_fill` (output ÷ demand over food, housing, apparel, transport, health) at the declared cell, F = 10: US 0.501, DE 0.873. `ess_met` (share of people whose delivered essentials hours reach the broad basket, 895.5 h US, 573 h DE) is 0.042 US and 1.000 DE. **`ess_met` is a cliff, not a smooth measure**: it moves from 0.555 to 0.098 in the US between m = 0 and m = 0.35 at F = 3.78 while `ess_fill` moves 0.659 → 0.612. Quote `ess_fill`.

**G. Unused allowance at age 40** (ρ × 40 years of credit, less 40 years of delivered consumption), median person, hours: declared cell F = 10 — US 153,157, DE 152,469, every person positive. F = 2: US 33,911 (83% positive), DE 31,813 (86%). Compare 55,200 h (40 × 1,380) a median person has consumed by 40 at today's median. At F = 10 the gate has no work to do in either method, with or without these two changes.

## 4. What this does not show

1. **The labour ceiling is the Q1B number, not behaviour.** The stable-band population already works 1,496 h/head/yr, above the Q1B band's upper edge (1,202). So "new work capped by Q1B" means: total hours may not exceed 1,202 per head. Once a person's work falls below that, k has room; at k ≥ 0.83 the cap binds and m no longer matters. The headline 0.872 (DE) and 0.473 (US) are 1,202 h ÷ hours per unit. A different band edge (595 – 1,202 is the stated range) moves them directly.
2. **No per-category energy.** The repo has no energy by consumption category (Q6.md line 82: EXIOBASE energy satellite empty). Energy and materials are one fixed total, the figure `stable_band_kappa.py` / `stable_band_methods.py` use. The request asked for energy per category; that part is **not run**. A category-level energy ceiling could make housing or transport bind first, and this run cannot say.
3. **Wants stop at the top fifth.** At F = 10 every person wants exactly 1.791 units (US) or 1.415 (DE). The model has no data on what someone with 3.75 × the median allowance (F = 10, US) would want beyond the top fifth; the request itself notes no study comes near it. The F = 10 and F = 14 rows are the same wants by construction.
4. **m and k are taken from the request, not tested.** They come from research on unconditional money (Alaska offset 0.83, Kenya multiplier 2.5), none near an allowance of 2.6 – 3.8 times the median life.
5. **The allowance is a yearly flow ρ·(F + work)·365,** not the cumulative stock; the second-pass sensitivity (allowance recomputed on reduced work) shows no change at the declared cell because the top fifth is reached either way.
6. **Hours per category are borrowed.** Domestic embodied hours per CE bucket from `track1_by_category.py` (612 h/capita), rescaled so the middle fifth's mix = 1,380 h (US) or 883 h (DE). The German run uses US intensities with German mixes and sizes. CE spend includes transfers (rent, mortgage interest, insurance) that carry no hours (A1); DE spend is PPS per adult-equivalent, US spend is per person. Mix differences move hours per unit by only 2% (US, 1.022 to 1.000) and 6% (DE, 0.943 to 1.028), so mix is nearly irrelevant to the result; size is what matters.
7. **A fifth's mix is that fifth's average, not a person's.** Each person is assigned a fifth by rank of baseline want; a person above their fifth's level takes the higher fifth's size.
8. **R_phys for DE is 88,216 here and 88,196 in `stable_band_methods.py`** (that file used a rounded ratio). Difference 0.02%.

## 5. Re-run

```
python 06-simulation/wants-follow-allowance/wants_follow_allowance.py --test     # 10 self-tests, each can fail
python 06-simulation/wants-follow-allowance/wants_follow_allowance.py > 06-simulation/wants-follow-allowance/RUN.txt
```
Seed 7 (`stable_band.RNG_SEED`), N = 60,000, about 20 seconds. Deterministic: no random draws beyond `stable_band.build_people`.
