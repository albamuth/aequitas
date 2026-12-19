# Waste by sector — declared before the run

> **Written:** 2026-12-18, before any figure of this run was computed.
> **Request:** `sr-20261120-waste-by-sector-and-the-plausible-range-of-r` (author's ruling of 2026-11-19).

## Terms used here

| Term | What it means |
|---|---|
| **The anchor** | 1,380 hours a year: the work of other people behind a typical US life (Foundations §3.9) |
| **`F`** | The baseline credit, in hours a day |
| **ρ** | The debit tolerance, the multiplier in the consumption gate `D ≤ ρ·(C + P)` |
| **ρ\*** | The upper edge: the ρ above which the consumption gate stops rationing |
| **Capacity share** | What the economy can make, as a share of what people want. The band runs assume 85% for the US method. Nobody measured it |
| **Waste share, `w`** | The share of the 1,380 hours that a class of waste takes |
| **Class A** | A product or a service that was made and did no good |
| **Class B** | Work that exists only because of money |
| **Class C** | Spending that is a choice about the standard of living |
| **Class D** | People who want work and have none |

## The inputs are fixed

The rows are the ones in `02-research/Data_sector-waste.md`, version 0.2. No row is changed after a result is seen. The typed copy in `waste_by_sector.py` is tested against that file.

## Choices made now, because the rows do not settle them

| # | The choice | Why |
|--:|---|---|
| 1 | **Sector hours come from EXIOBASE 2022**, by the method of `essentials-basket/essentials.py`, scaled by 1,380 ÷ 1,398 | The rows say "the hours behind US food" and "clothing made". The notes ask the run to use its own hours by sector |
| 2 | **Food, low: 14% of the hours of food eaten at home. Food, high: 29% of food eaten at home and of hotels and restaurants** | The food note counts food service as food hours. The product "hotels and restaurants" has hotels in it, so the high case is too high by that part |
| 3 | **Goods that fail early use the three shares of the goods note, each on its own sector hours.** Cars 0% and 13.3%. Furnishings and equipment 7.8% and 35%. Clothing 0% and 25% | The goods note says: use the run's own hours in place of its 180 |
| 4 | **Furnishings and equipment** are three EXIOBASE products: furniture and other manufactured goods, machinery and equipment n.e.c., electrical machinery n.e.c. Computers, radio and television are left out | The goods note's sources are appliances and furniture |
| 5 | **Housing: 0.8% and 1.5% of shelter services plus the building of a home** (31 h low, 61 h high, Track 2) | The row is a share of the housing stock |
| 6 | **Health care: 4 h and 19 h**, as the row gives them | The row is already in hours of the 1,380 |
| 7 | **Class B, as the row is written: 5.3% and 12.4% of the 1,380 hours.** One hour is added back for a network's own work (Foundations §4.7, illustrative) | The request says so |
| 8 | **Class B, second reading, printed beside the first:** the same shares on the hours worked inside the United States only | The shares are shares of US jobs. About half of the 1,380 hours are worked in other countries, where the share of money-only work is not known. **The headline uses the row as written** |
| 9 | **Class C, armed forces: 1.5% and 2.9% of the 1,380 hours** | The row is a share of the labour force |
| 10 | **Class C, consumption above a typical life:** wants above a cap are removed. The cap is set so that the removed share of all wants is 16.8% (low) and 27.7% (high) | The row is about the top of the spread, so the cut is taken from the top and not from every person |
| 11 | **Classes are combined by multiplying what is left:** `1 − w = (1 − a)(1 − b)(1 − c)` | A cut in one class leaves fewer hours for the next class to be a share of |
| 12 | **Class D is not added.** It is printed as a point inside the band of hours of `scenario-suite/Q1B_DEPLOYABLE_LABOUR.md` | Rule 5 of the data note |
| 13 | **The peer methods are not multiplied by the US waste shares.** One extra row is printed: the German method with food waste out | Rule 3 and rule 4 of the data note: part of class B is inside the gap between the US and Germany, and food waste is not |
| 14 | **The essentials baskets lose the waste of their own sectors**, and not the average share | The narrow basket is food, clothing, shelter and care, where class A sits |
| 15 | **Energy is not computed again.** 0.19 is printed beside the result | No table of energy by sector is in this run |

## Outcomes, declared before the run

**Three thresholds, from the request.** 15% of hours closes the US envelope: 13.80 × 0.85 = 11.73 hours a unit. 25% to 29% more closes the world gap from the peer methods. 37.5% closes it from the US method.

| # | Kind | The statement | What it means if it fails |
|--:|---|---|---|
| L1 | **Level** | With no waste taken out, this run gives the published one-day edges: ρ\* = 1.017, 0.485, 0.330 and 0.253 at `F` = 2, 6, 10 and 14, each within 0.005 | The instrument is not the one that made the published band. The run is void |
| L2 | **Level** | The sector hours give 1,398 h for all US consumption, 131 h for food at home and 121 h for clothing, each within 1 h | The sector table is not the one the essentials basket used. The run is void |
| L3 | **Level** | Hours worked in finance, insurance, real estate and business services behind US consumption are at least 171 h of the 1,380 | The high value of class B, 171 h, is more than all the hours worked in the sectors it comes from. The row as written cannot be right in hours, and the second reading (choice 8) is the one to use |
| O1 | Size | **A and B together are under 15% in the low case** | The measured waste alone closes the US envelope. The author's claim holds for the US on the firm figures |
| O2 | Size | **A and B together are 15% or more in the high case** | Fails: even the most that the sources support leaves the US short of its own wants |
| O3 | Size | **A and B together are under 25% in the high case.** This is the call that the request made on 2026-11-19 | Fails: the waste is larger than Claude expected |
| O4 | Size | **A and B together are under 37.5% in the high case** | Fails: the world can live a typical US life by the US method with the waste out |
| O5 | Size | **The edge at `F` = 10 for A and B, low case, is between 0.330 and 0.60** | Above 0.60: a small cut in waste moves the edge far, so the edge is a weak guide. Below 0.330: the run has a fault |

**What cannot fail, and so is not a result.** An edge exists only while the capacity share is under 100%. That follows from the arithmetic: capacity share = 0.85 ÷ (1 − `w`). It is printed and not counted as a finding.

**The 85% is still an assumption.** Every figure of this run starts from it. The run says how far waste moves the band from that start. It does not measure the start.
