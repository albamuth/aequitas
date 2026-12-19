# Waste by sector, and what it does to the band

> **Version:** 0.1
> **Date:** 2026-12-18
> **Request:** `sr-20261120-waste-by-sector-and-the-plausible-range-of-r` (author's ruling of 2026-11-19)
> **Declared before the run:** [`DECLARED.md`](DECLARED.md) · **Transcripts:** [`RUN.txt`](RUN.txt), [`SECTOR_HOURS_RUN.txt`](SECTOR_HOURS_RUN.txt)

> **⚠️ The author's ruling, 2026-12-18: this is not a serious test. Quote no figure from it.** *"There are too many assumptions for this to be a serious test. A lot of labor besides money only work is also non productive, like advertising, marketing, and sales. We can't just assume these numbers though, the data must come from somewhere."*
>
> **What is measured and what is assumed.** The numbers of jobs are from published tables. The share of each job that is waste is a guess of the note's writer: for advertising, marketing and sales it is 0% in the low case, and 25% to 90% in the high case. The capacity of 85% of wants is assumed. The wants of the 60,000 simulated people are assumed. The run stays here as a test of the method.

## The answer

**The waste that the sources measure is 5% to 8% of the hours behind a typical US life. The most that the sources support is 17% to 22%.**

- **On the measured figures, the United States still cannot make all that its people want.** Capacity goes from the assumed 85% of wants to 90% to 92%.
- **On the highest figures, it can.** Capacity is 102% to 109% of wants, and the band has no upper edge.
- **The world test fails in every case.** The world's hours cover 0.63 of a typical US life for everyone today. With the waste out they cover 0.66 to 0.68 on the measured figures, and 0.75 to 0.80 on the highest ones. The test needs 1.0.

**Every figure starts from the assumed 85%. Nobody measured it.** This run says how far the waste moves the band from that start.

## Terms used here

| Term | What it means |
|---|---|
| **The anchor** | 1,380 hours a year: the work of other people behind a typical US life (Foundations §3.9) |
| **`F`** | The baseline credit, in hours a day |
| **ρ** | The debit tolerance, the multiplier in the consumption gate `D ≤ ρ·(C + P)` |
| **ρ\*** | The upper edge: the ρ above which the consumption gate stops rationing |
| **Capacity share** | What the economy can make, as a share of what people want |
| **Waste share, `w`** | The share of the 1,380 hours that a class of waste takes |
| **Low** | What the sources measure. **High:** the most that a source supports |
| **Class A** | A product or a service that was made and did no good |
| **Class B** | Work that exists only because of money: lending, insurance, billing, selling |
| **Class C** | Spending that is a choice about the standard of living: armed forces, and consumption above a typical life |
| **Class D** | People who want work and have none |
| **One-day edge** | ρ\* for a ledger that starts today |
| **Cumulative edge** | ρ\* for ledgers that are rebuilt to each person's birth (Foundations §4.4) |
| **Break-even** | The ρ at which a year of baseline credit balances a year of typical consumption: hours a year ÷ (365 × `F`) |

## 1. The question

> Waste by sector and the plausible range of rho. Take the 1,380 h/yr anchor by sector (median-lifestyle, tracks 1 and 3). For each sector apply the low and the high share of hours that are waste, from 02-research/Data_sector-waste.md, in four classes kept apart: A, product or service made that did no good; B, work that exists only for money; C, spending that is a choice of standard; D, people who want work and have none. Report hours per unit and capacity as a share of wants for A, A+B and A+B+C at low and high; rho* at F = 2, 6, 10, 14 by the stable_band_kappa method, or no edge; the world ratio beside 0.63; energy beside 0.19. Report D only as a point inside the Q1B band of hours, never added to it. Add the network's own work back at the Foundations 4.7 figure and mark it illustrative. Obey the five rules against counting twice in Data_sector-waste.md. A sector with no sourced share runs at 0 and is listed. Declared thresholds: 15% of hours closes the US envelope (13.80 x 0.85 = 11.73 h a unit); 25 to 29% closes the world gap at the peer methods; 37.5% at the US method. My call: A+B is under 25%.

## 2. The outcomes that were declared before the run

| # | Kind | The statement | Result |
|--:|---|---|---|
| L1 | Level | With no waste out, the run gives the published edges 1.017, 0.485, 0.330 and 0.253, each within 0.005 | **Holds.** 1.017, 0.485, 0.330, 0.253 |
| L2 | Level | The sector hours give 1,398 h in all, 131 h for food at home and 121 h for clothing, each within 1 h | **Holds.** 1,398.1, 131.0, 121.3 |
| L3 | Level | Hours worked in finance, insurance, real estate and business services behind US consumption are at least 171 h of the 1,380 | **Fails.** They are 139.5 h. See section 4 |
| O1 | Size | A and B together are under 15% in the low case | **Holds.** 7.6%, or 5.2% with class B on US hours only |
| O2 | Size | A and B together are 15% or more in the high case | **Holds.** 22.2%, or 17.0% |
| O3 | Size | A and B together are under 25% in the high case | **Holds.** 22.2% |
| O4 | Size | A and B together are under 37.5% in the high case | **Holds.** 22.2% |
| O5 | Size | The edge at `F` = 10 for A and B, low, is between 0.330 and 0.60 | **Holds.** 0.384 one-day, 0.350 cumulative |

## 3. The hours of each sector

**Source:** EXIOBASE 2022, by the method of [`essentials-basket/`](../essentials-basket/README.md). The hours count work anywhere on Earth behind what US households, non-profit bodies and government consume. They are scaled by 1,380 ÷ 1,398 to the anchor.

| Sector | Hours of the 1,380 |
|---|--:|
| Food eaten at home | 129.3 |
| Hotels and restaurants | 77.6 |
| Clothing and footwear | 119.7 |
| Furnishings and equipment | 92.5 |
| Vehicles | 35.2 |
| Shelter services | 37.1 |
| Health and social care | 249.5 |
| Public administration and defence | 114.2 |
| **All hours that are worked inside the United States** | **731.3, which is 53.0%** |

## 4. Class B: the row is larger than the sectors it comes from

**The row says that money-only work is 5.3% to 12.4% of all US jobs, and it takes that as 73 to 171 hours of the 1,380.** The note that made the row says: "Nobody has checked that." This run checked it.

| Hours worked behind US consumption, of the 1,380 | Anywhere | Inside the US |
|---|--:|--:|
| Finance and insurance | 52.2 | 39.8 |
| Real estate and renting | 7.3 | 6.6 |
| Other business services | 79.9 | 52.9 |
| **Sum** | **139.5** | **99.3** |

**In plain words: all the work in these sectors is 139.5 hours, and the high value of the row is 171 hours.** The row also counts billing clerks and sellers in other sectors, so 171 hours is not impossible. But 47% of the 1,380 hours are worked in other countries, mostly on farms and in factories, and the row's shares are shares of US jobs.

**So class B is printed two ways.** *As written* applies the share to all 1,380 hours. *On US hours only* applies it to the 731 hours that are worked inside the United States. **The second is the safer reading.** The first was declared as the headline before the run, so both are in every table.

## 5. The waste, in hours

**Class A.** Each share is applied to the hours of its own sector.

| | Low | High |
|---|--:|--:|
| Food: 14% of food at home; 29% of food at home and of hotels and restaurants | 18.1 h | 60.0 h |
| Clothing: destroyed before use, and worn out early | 4.8 h | 38.0 h |
| Furnishings and equipment that fail early | 7.2 h | 32.4 h |
| Vehicles that fail early | 0 h | 4.7 h |
| Housing that is empty and usable | 0.5 h | 1.5 h |
| Health care that did no good | 4.0 h | 19.0 h |
| **Class A** | **34.6 h, 2.5%** | **155.6 h, 11.3%** |

**Worked, for food, high:** (129.3 + 77.6) × 0.29 = 60.0 h. With food at home only it is 129.3 × 0.29 = 37.5 h.

**Class B,** after 1 hour is added back for a network's own work (Foundations §4.7, an illustrative figure).

| | Low | High |
|---|--:|--:|
| As the row is written | 72.1 h, 5.2% | 170.1 h, 12.3% |
| On US hours only | 37.8 h, 2.7% | 89.7 h, 6.5% |

**Class C.** Armed forces: 1.5% to 2.9% of the hours, which is 21 to 40 h. Consumption above a typical life: 16.8% to 27.7% of all wants, cut from the top.

**The classes combine by what is left.** Worked, A and B, low: 1 − (1 − 0.025) × (1 − 0.052) = 7.6%.

## 6. What the waste does to capacity

**The rule.** With a share `w` of the hours out, the same life takes 1,380 × (1 − `w`) hours. The same energy and materials then make 1 ÷ (1 − `w`) times as much. So the capacity share is 0.85 ÷ (1 − `w`).

| Case | `w` | Hours for the same life | Hours a unit | Capacity, as a share of wants | World ratio |
|---|--:|--:|--:|--:|--:|
| No waste out | 0% | 1,380 | 13.80 | 85.0% | 0.625 |
| A, low | 2.5% | 1,345 | 13.45 | 87.2% | 0.641 |
| A and B, low, B on US hours only | 5.2% | 1,309 | 13.09 | 89.6% | 0.659 |
| **A and B, low** | **7.6%** | **1,275** | **12.75** | **92.0%** | **0.676** |
| A, high | 11.3% | 1,224 | 12.24 | 95.8% | 0.704 |
| A and B, high, B on US hours only | 17.0% | 1,145 | 11.45 | 102.5% | 0.753 |
| **A and B, high** | **22.2%** | **1,074** | **10.74** | **109.3%** | **0.803** |
| A, B and armed forces, low | 9.0% | 1,256 | 12.56 | 93.4% | 0.687 |
| A, B and armed forces, high | 24.5% | 1,042 | 10.42 | 112.5% | 0.827 |

**Worked, A and B, low:** 0.85 ÷ (1 − 0.076) = 92.0%. World: 6.5 ÷ (10.4 × 0.924) = 0.676.

**The thresholds.** 15% of hours closes the US envelope. 37.5% closes the world gap by the US method. **The low cases pass neither. The high cases pass the first only.**

**The peer methods are not multiplied by these shares.** Part of class B is inside the gap between the US and Germany. Food waste is not: by one source Germans waste as much food a person as Americans. The German method with food waste out takes 1,122 to 1,139 hours, and the world ratio is 0.76 to 0.77.

**Energy is not computed again.** It stays at 0.19 of what is needed (Foundations §3.9).

## 7. The band's upper edge, ρ\*

**Each cell is the one-day edge, then the cumulative edge.** One population of 60,000 people, seed 7. The cumulative edge is the mean of five draws of ages, and the five agree to 0.0001.

| Case | Capacity | `F` = 2 | `F` = 6 | `F` = 10 | `F` = 14 |
|---|--:|--:|--:|--:|--:|
| No waste out | 85.0% | 1.017 / 1.017 | 0.485 / 0.485 | 0.330 / 0.330 | 0.253 / 0.253 |
| A, low | 87.2% | 1.083 / 1.083 | 0.506 / 0.506 | 0.343 / 0.343 | 0.262 / 0.262 |
| A and B, low, B on US hours only | 89.6% | 1.176 / 1.176 | 0.535 / 0.535 | 0.361 / 0.359 | 0.275 / 0.257 |
| **A and B, low** | **92.0%** | **1.291 / 1.291** | **0.573 / 0.573** | **0.384 / 0.350** | **0.292 / 0.251** |
| A, high | 95.8% | 1.592 / 1.592 | 0.675 / 0.563 | 0.447 / 0.339 | 0.339 / 0.243 |
| A and B, high, either reading | 102.5% to 109.3% | no edge | no edge | no edge | no edge |
| A, B and C, low | 112.3% | no edge | no edge | no edge | no edge |
| A, B and C, high | 155.6% | no edge | no edge | no edge | no edge |

**In plain words: at `F` = 10 the measured waste moves the one-day edge from 0.330 to between 0.36 and 0.38.** On the highest figures there is no edge, because the economy then makes more than people want.

### The cumulative edge stops at break-even

**Where the one-day edge is above break-even, the cumulative edge stays at break-even.** Above break-even a person who joins has years of unused debit limit, and they can use it in their first year.

**Worked, A and B, low, at `F` = 10.** The same life takes 1,275 hours. Break-even is 1,275 ÷ (365 × 10) = 0.349. The one-day edge is 0.384. The cumulative edge is 0.350.

**Break-even falls as waste is cut.** So at `F` = 14 the cumulative edge goes down a little as waste comes out: 0.253 with no waste out, 0.251 for A and B low, and 0.243 for A high.

### The band at `F` = 2, on the broad essentials basket

The baskets lose the waste of their own sectors. With no waste out, the broad basket is 826 to 965 h, and the band is closed at `F` = 2.

| Case | Broad basket | Lower edge | Upper edge | The band |
|---|--:|--:|--:|---|
| No waste out | 826 – 965 h | 1.132 – 1.322 | 1.017 | Closed |
| A, low | 792 – 931 h | 1.085 – 1.276 | 1.083 | Closed |
| A and B, low, B on US hours only | 770 – 906 h | 1.055 – 1.241 | 1.176 | Open at the low end of the basket, closed at the high end |
| A and B, low | 751 – 882 h | 1.028 – 1.209 | 1.291 | Open |
| A, high | 702 – 841 h | 0.961 – 1.152 | 1.592 | Open |

At `F` = 6, 10 and 14 the band is open in every case, on both baskets.

## 8. Class D, a point inside the band of hours

People in the US work 0.61 to 0.67 of the hours behind their own typical life. With every person who wants work at work, it is 0.66 to 0.73. People in other countries work the rest.

| Case | Hours worked now, as a share of the need | With all who want work |
|---|--:|--:|
| No waste out | 0.61 – 0.67 | 0.66 – 0.73 |
| A and B, low | 0.66 – 0.73 | 0.71 – 0.79 |
| A and B, high | 0.78 – 0.86 | 0.85 – 0.94 |

Class D is not added to any waste share above. It is inside the project's own band of hours ([`Q1B_DEPLOYABLE_LABOUR.md`](../scenario-suite/Q1B_DEPLOYABLE_LABOUR.md)).

## 9. Seen after the run, and not declared before it

**The cut in consumption above a typical life closes the US gap with no other cut.** 0.85 ÷ (1 − 0.168) = 102%. This is arithmetic on the assumed 85% and on one row. The row is a share of money and not of hours. It is a choice about the standard of living, and not a saving. It does nothing for the world test, because a typical life has no such consumption in it.

## 10. What this does not show

1. **It does not measure the 85%.** If the true start is 80%, the US envelope needs 20% of hours and not 15%.
2. **It does not show that the waste can be cut.** The rows are waste that exists. The one measured cut in the notes is the United Kingdom's: edible food waste at home fell by 24% in 15 years.
3. **It holds wants fixed.** People may want more when the same life takes fewer hours.
4. **Several rows are one writer's judgement, and most sources were read through a tool that sums up a page.** The split of each industry in class B is the main one. No digit here is ready for a public document.
5. **The high food case is too high.** The product "hotels and restaurants" has hotels in it, and a wasted plate does not waste all of the cook's work.
6. **Longer-lived goods need more repair, and the repair hours are not added back.**
7. **Class B on US hours only assumes that other countries have no money-only work in what they make for the US.** They have some. So the true figure is between the two readings.
8. **Energy is not computed again.** A cut in office work saves little energy.
9. **One population draw.** The five draws of ages agree, so the spread printed is not a measure of how sure the edge is.
10. **A sector with no sourced share ran at 0:** transport, schooling, telecoms, utilities, and public administration other than the armed forces.

## 11. The command and the seed

```bash
cd 06-simulation/waste-by-sector
python sector_hours.py            # about 3 minutes; reads data/exiobase/IOT_2022_pxp.zip
python sector_hours.py --test     # 4 self-tests
python waste_by_sector.py --test  # 6 self-tests
python waste_by_sector.py         # about 2 minutes
```

Population: 60,000 people, seed 7 (`stable-band/stable_band.py`). Ages: seeds 11 to 15. 100 yearly periods. Assumed capacity: 85% of wants.
