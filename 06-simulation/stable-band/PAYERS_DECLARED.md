# Declared before the run (2026-10-30) — request sr-20261029-re-run-stable-band-methods-py-the-kappa-tied

Written before `stable_band_payers.py` was run in full.

## Inputs

| Peer | Ratio to US | Yearly demand h = 1,380 x ratio | kappa = h/365 | Capacity = 778,955 / (h/100) | Capacity / wants (66,407) |
|---|--:|--:|--:|--:|--:|
| Germany, Japan | 0.836 | 1,153.7 | 3.1608 | 67,515 | 1.017 |
| France | 0.858 | 1,184.0 | 3.2438 | 65,790 | 0.991 |
| Sweden | 0.873 | 1,204.7 | 3.3007 | 64,658 | 0.974 |
| US control | 1.000 | 1,380 | 3.7808 | 56,446 | 0.850 |

- Spain left out (data gap), as requested. Population, ages, M = 100, floor-only past credit, past debit = the method's own yearly figure: as `stable_band_methods.py`.
- ASSUMPTION A (declared, not measured): both essentials baskets (narrow 516-655 h, broad 826-965 h) scale by the same ratio as the median lifestyle.
- Pass rule for "rations": admitted real units <= capacity. Upper edge = highest rho passing it. "none" = passes at every rho up to the grid top 4.0.
- rho_sat = lowest rho at which >= 99.9% of wants are admitted.

## Reasoning, stated so it can be wrong

- Admitted units cannot exceed wants (66,407). Germany/Japan capacity 67,515 is above wants, so the capacity test cannot fail there: no upper edge (model-entailed, brief 4b). France and Sweden capacity is below wants, so an edge can exist. Those are the cells that can fail.
- One-day admitted depends on rho/kappa only. So rho*(peer) = rho*_US-at-that-capacity-share x (ratio).

## Outcomes

| # | Kind | Declaration | It fails if |
|---|---|---|---|
| O1 | Level | Germany/Japan (0.836): every edge, one-day and cumulative, F = 2, 10, 14, is "none" (censored) | any edge is a number |
| O2 | Level | France (0.858) and Sweden (0.873): an edge exists (a number below 4.0) at every F, one-day and cumulative | any is censored |
| O3 | Level | One-day edge at F = 10: France in [0.55, 0.85]; Sweden in [0.40, 0.65] | outside either range |
| O4 | Level | One-day edge at F = 2: France in [1.3, 2.6]; Sweden in [1.0, 2.2] | outside either range |
| O5 | Level | Break-even arithmetic kappa/(365 F) = h/(365 F), 3 decimals; e.g. Sweden F = 10: 0.330, France F = 2: 1.622 | any differs |
| O6 | Level | Band open on the broad basket at F = 10 and 14 for all three peers; at F = 2, open for 0.836 and 0.858 | closed at any of those |
| O7 | Instrument | US control reproduces 1.017 / 0.330 / 0.253 within 0.01 | gap > 0.01 |
| O8 | Relation | Edge rises with capacity share: edge(Sweden) < edge(France) at the same F in rho units per ratio, i.e. edge/ratio is lower for the tighter capacity | order reversed |
| O9 | Level | Cumulative edge within 5% of one-day edge at every cell where both exist | gap > 5% |

## Declared before the run (2026-12-19): the peer ratios with paid leave taken out

**Why.** The peer ratios of 2026-10-30 came from the hours table as it is, which counts paid holidays as work. With paid leave taken out (`06-simulation/median-lifestyle/q6_payers.py --pwt`, every payer, averages) the hours for each person are: United States 1,198; Germany 936; Japan 932; France 986; Sweden 996. The author asked on 2026-12-19 for the results that use the ratios to be run again and shown before any document changes.

| Input | Measured or assumed | Value |
|---|---|---|
| Peer ratio, Germany | Measured (2026-12-19) | 0.781 (was 0.836) |
| Peer ratio, Japan | Measured (2026-12-19) | 0.778 (was 0.836) |
| Peer ratio, France | Measured (2026-12-19) | 0.823 (was 0.858) |
| Peer ratio, Sweden | Measured (2026-12-19) | 0.831 (was 0.873) |
| The United States anchor, 1,380 hours | Measured earlier, **not run again** | Its home part uses 1,800 hours a job a year, which is an hours-worked figure. Its import part uses the hours table as it is |
| The envelope (778,955 debit-hours), the wants (66,407 units), the people, the seeds | As in the run of 2026-10-30 | |
| Assumption A: each essentials basket scales by the peer's ratio | **Assumed**, as before | |

| # | Kind | Declaration | It fails if |
|---|---|---|---|
| Q1 | Level | Capacity as a share of wants: Germany 108.8%, Japan 109.3%, France 103.3%, Sweden 102.3% | any differs by more than 0.2 points |
| Q2 | Level | Every upper edge, one-day and cumulative, at F = 2, 6, 10, 14 and 16, is "none" for all four peers, because capacity is above wants | any edge is a number |
| Q3 | Instrument | The US control reproduces 1.017 / 0.330 / 0.253 at F = 2 / 10 / 14 | a gap above 0.01 |
| Q4 | Level | The band is open on the broad basket at every floor asked, for all four peers | closed at any |
| Q5 | Level | Break-even h ÷ (365 F) at F = 10: Germany 0.295, Japan 0.294, France 0.311, Sweden 0.314 | any differs in the third decimal by more than 1 |

**What it cannot show.** Whether the people of a peer country want the same 66,407 units. The peer's own essentials basket, which nobody has measured. Whether the anchor of 1,380 hours would move with a new run of its import part.

**A second run on the same day (2026-12-19).** A test withdrew the paid-leave step behind the ratios above (see `06-simulation/essentials-by-category/DECLARED.md`). The repaired ratios are Germany 0.815, Japan 0.804, France 0.849 and Sweden 0.860. For this second run the declaration was made in that file: the German ratio between 0.80 and 0.85 (H4, held), and whether the French and Swedish methods have an upper edge left open (H6). By arithmetic the capacities are 104.3%, 105.7%, 100.1% and 98.8% of the wants. Result: France has no upper edge; Sweden has one.

## Declared before the run (2026-12-19): the assumed share of the US method, at the repaired peer ratios

**Why.** The author chose on 2026-12-19 to put the repaired peer ratios into the Measurements paper. That paper has a table of the cumulative upper edge at `F` = 2 for an assumed US share of 70% to 90% (`stable_band_capshare.py`, runs of 2026-12-12 and 2026-12-13). The table was made at the ratios 0.836, 0.858 and 0.873. This run repeats it at 0.804 (Japan), 0.815 (Germany), 0.849 (France) and 0.860 (Sweden). Nothing else changes.

| # | Kind | Declaration | It fails if |
|---|---|---|---|
| S1 | Rule of the model | A peer has an upper edge exactly where the assumed share is below its ratio. At 90% and at 85%: Japan, Germany and France have none; Sweden has one at 85% and none at 90%. At 80%, 75% and 70%: all four have one | any cell differs |
| S2 | Level | Germany's cumulative edge at `F` = 2 and an assumed 80% is between 1.54 and 1.65. Its break-even there is 1.541 | outside |
| S3 | Level | At an assumed 70%, the cumulative edge at `F` = 2 is between 0.70 and 1.00 for all four peers | any outside |
| S4 | Instrument | The US control row is the same as in the earlier runs | any differs |

**How S1 to S4 came out:** all four held. S1 in all 20 cells; S2 1.553; S3 0.889, 0.859, 0.785, 0.766; S4 at 85% (1.017). The table is in `RESULTS_PAYERS_PAID_LEAVE.md`, section 8.
