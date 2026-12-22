# Anchor sweep: hours per job and median/mean ratio

> **Date:** 2026-12-21 · **Script:** [`sweep.py`](sweep.py) · 8 self-tests · seed 20261221 · runs in under 5 seconds

## 1. The question

> Sweep the two single-number assumptions MEDIAN_LIFESTYLE_RESULT.md names as its biggest (hours per job, and the median/mean ratio) across defensible bands, and report the resulting low and high of the median-adult anchor (now 1,380 h/yr, stated as 1,350-1,400). Say whether the stated 1,350-1,400 range contains the swept band, and print the anchor values at which the 30% shock rate (0.19 x anchor/1,380 at F = 10) crosses the narrow basket's top line 655/3,650 and the broad basket's bottom line 826/3,650.

## 2. Outcomes declared before the run

| # | Kind | Declared outcome |
|---|---|---|
| D1 | Level | The swept joint band lies inside 1,350–1,400. **I expected this to fail:** a median/mean of 0.90 alone gives about 1,545 h |
| D2 | Level | The two flip anchors are 1,303 h (narrow top) and 1,644 h (broad bottom), within ±1 h |
| D3 | Level | Hours per job moves the anchor by more than 50 h across 1,600–2,000 |
| D4 | Change | Median/mean moves the anchor more than hours per job does |

**Bands, and why.** Hours per job: 1,700–1,900 (narrow), 1,600–2,000 (wide). The OECD figure for the US is about 1,811, and part-time jobs pull an all-job average down. Median/mean: 0.80–0.90 (narrow), 0.75–0.95 (wide). 0.80 is the typed value. 0.86 is the measured US middle-fifth ratio in hours, and 0.85 in spending ([`MIDDLE_FIFTH.md`](../median-lifestyle/MIDDLE_FIFTH.md)). Surveys miss the very rich, so the true ratio may be lower than 0.85; that is why the wide band goes down to 0.75.

## 3. How the anchor is built, and a finding about it

anchor = (EXIOBASE domestic 671.2 + EXIOBASE foreign 604.9) × (335 M people ÷ 259 M adults) × median/mean + Tracks 2 and 4.

- At the stated point: 1,276.2 × 1.2934 × 0.80 = 1,320.5 h. Tracks 2 and 4 are then 59.5 h (their own files give 32–93 h).
- **Hours per job (1,800) is not in this sum.** EXIOBASE reports hours directly. Hours per job enters only Track 1 (the BLS matrix, 612 h per person), which is used as a cross-check. The file calls hours per job one of "two big assumptions", but in the stated build it moves the anchor by **0.0 h**.
- **Basis A** is the build as it stands. **Basis B** is a test of my own: use the Track 1 figure (612 × hours/1,800) in place of the EXIOBASE domestic figure. It is the only route by which hours per job can act. At the stated point it gives 1,318.7 h.

## 4. The numbers (h/yr per median adult)

| Case | Low | High | Swing | Inside 1,350–1,400? |
|---|--:|--:|--:|---|
| A: hours/job 1,600–2,000, alone | 1,380.0 | 1,380.0 | 0.0 | yes (inert) |
| A: median/mean 0.80–0.90, alone | 1,380.0 | 1,545.1 | 165.1 | **no** |
| A: median/mean 0.75–0.95, alone | 1,297.5 | 1,627.6 | 330.1 | **no** |
| B: hours/job 1,700–1,900, alone | 1,282.7 | 1,354.7 | 71.9 | **no** |
| B: hours/job 1,600–2,000, alone | 1,246.8 | 1,390.6 | 143.8 | **no** |
| **A: joint, narrow** | **1,380.0** | **1,545.1** | 165.1 | **no** (MC 5–95%: 1,388 – 1,537) |
| A: joint, wide | 1,297.5 | 1,627.6 | 330.1 | no (MC 5–95%: 1,314 – 1,611) |
| **B: joint, narrow** | **1,282.7** | **1,518.3** | 235.6 | **no** (MC 5–95%: 1,316 – 1,482; median 1,398) |
| B: joint, wide | 1,171.7 | 1,642.8 | 471.1 | no (MC 5–95%: 1,236 – 1,567) |
| Tracks 2+4 at their own ranges, stated m and H | 1,352.5 | 1,413.5 | 61.0 | about (this is where 1,350–1,400 came from) |

**Answer: no.** The stated 1,350–1,400 does not contain the swept band. The joint narrow band is 1,283–1,545 h (basis B) or 1,380–1,545 h (basis A). The stated range is 50 h wide. The swept band is 165–236 h wide, which is 3 to 5 times wider.

## 5. The flip points

| Line | Shock rate | Anchor where the 30% shock rate reaches it | Median/mean that gives it (basis A) |
|---|--:|--:|--:|
| Narrow basket top, 655/3,650 | 0.17945 | **1,303.4 h** | 0.754 |
| Broad basket bottom, 826/3,650 | 0.22630 | **1,643.7 h** | 0.960 |

The stated range gives rates of 0.1859 to 0.1928, so it sits between the two lines. At 1,380 h the rate is 0.19.

- **Narrow line (1,303 h).** The narrow joint band in basis B (low 1,283) and the wide band in basis A (low 1,297.5) contain it. In basis A with the narrow band, it is not reached. **Reaching it needs a median/mean near 0.75, or hours per job near 1,650 on basis B.**
- **Broad line (1,644 h).** **No swept band reaches it,** except that the wide corner of basis B comes within 1 h (1,642.8). It needs a median/mean of 0.96 on basis A, which no measurement supports.

## 6. Declared outcomes against results

| # | Result |
|---|---|
| D1 | **Failed as predicted.** The swept band is not inside 1,350–1,400 in any of the 8 joint or single cases that move the anchor |
| D2 | **Held.** 1,303.4 and 1,643.7 |
| D3 | **Held on basis B only** (143.8 h). On basis A, 0.0 h |
| D4 | **Held.** 165 h against 0 h (A), and 159 h against 72 h (B, narrow bands) |

## 7. What this does not show

1. **The bands are my choices.** The 0.80–0.90 and 1,700–1,900 bands are defensible, not measured. A different band gives different low and high values. Only the finding that the stated range is too narrow does not depend on the exact band.
2. **The uniform draws carry no weight of belief.** Monte Carlo percentiles treat every value in a band as equally likely. They are not confidence intervals.
3. **Tracks 2 and 4 were held at a back-solved 59.5 h** (the same in every case on basis A). Track 4 swings 14 times by its carbon basis, and Track 2's build-hours is a Level-1 figure. Letting them vary alone gives 1,352–1,413.
4. **Basis B is my construction.** No one built the anchor that way. Its ERM figure (612 h) is a payroll-job basis and EXIOBASE (671 h) counts informal work too, so the two differ for reasons other than hours per job.
5. **The median/mean ratio is applied to the foreign hours as well.** 0.86 was measured for all payers in the US hours table, so using it there is fair. For the EXIOBASE foreign part, nobody has measured the ratio separately.
6. **The shock-rate formula (0.19 × anchor/1,380) is taken from the request.** I did not re-derive it, and the baskets' lines were taken as printed.
7. **Nothing here says which anchor is right.** The MIDDLE_FIFTH measurement (0.86) is a reason to move the anchor up to about 1,480 h on basis A, but the same file says the true ratio is lower than 0.86 because surveys miss the rich.

## 8. Command and seed

```
python 06-simulation/anchor-sweep/sweep.py --test
python 06-simulation/anchor-sweep/sweep.py        # seed 20261221, 100,000 draws per case
```
