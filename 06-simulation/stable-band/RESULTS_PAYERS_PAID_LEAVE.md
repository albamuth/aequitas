# Stable band at the peer ratios, with paid leave taken out

> **Version:** 0.3
> **Date:** 2026-12-19

**Script:** [`stable_band_payers.py`](stable_band_payers.py) with `--peers` · run transcript [`PAYERS_PAID_LEAVE_RUN.txt`](PAYERS_PAID_LEAVE_RUN.txt) · the run it repeats: [`RESULTS_PAYERS.md`](RESULTS_PAYERS.md) and [`RESULTS_PAYERS_F2-6-10-16.md`](RESULTS_PAYERS_F2-6-10-16.md)

## 1. The question

The author asked on 2026-12-19 for the peer ratio of 0.836 and the results that use it to be run again with paid holidays taken out, to see the numbers before any document changes, and then to have the hours tested against a second kind of source first.

**Terms.** A *peer ratio* is the hours of work behind everything one person of a country gets in a year, divided by the same figure for the United States. *Capacity* is the amount of real living that a fixed envelope of energy and materials delivers by a method. *Wants* are the 66,407 units of real living that the 60,000 simulated people want. The *upper edge* is the debit tolerance ρ above which the gate lets people take more than the capacity. `F` is the baseline credit in hours a day.

## 2. What was run, and what the test changed

**Two runs were made.**

1. **First run, with the first paid-leave step.** Ratios 0.781 (Germany), 0.778 (Japan), 0.823 (France), 0.831 (Sweden). Five outcomes were declared in [`PAYERS_DECLARED.md`](PAYERS_DECLARED.md) (Q1 to Q5) and all five held: every peer method delivered more than the wants, and no peer had an upper edge.
2. **The test.** The first step used the hours a worker of the national accounts with the hours table's own count of workers. The national accounts' total hours ([Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a10_e/default/table?lang=en), the OECD productivity database) did not support it in 18 of 29 European countries: it took too much out of Germany and too little out of the United States. The test and its result are in `06-simulation/essentials-by-category/DECLARED.md` and `RESULTS.md`.
3. **Second run, with the repaired step.** Ratios 0.815, 0.804, 0.849, 0.860. The ratio for Germany was declared before the run to lie between 0.80 and 0.85 (H4, held). Whether France and Sweden would have an upper edge was declared open (H6). **The figures below are from the second run.**

## 3. The numbers

### 3a. The peer ratios

| Country | Hours a person a year, the table as it is | Ratio | First step (withdrawn) | Ratio | **Repaired step** | **Ratio** |
|---|--:|--:|--:|--:|--:|--:|
| United States | 1,283 | 1.000 | 1,198 | 1.000 | **1,175** | 1.000 |
| Germany | 1,072 | 0.836 | 936 | 0.781 | **957** | **0.815** |
| Japan | 1,073 | 0.836 | 932 | 0.778 | **944** | **0.804** |
| France | 1,101 | 0.858 | 986 | 0.823 | **998** | **0.849** |
| Sweden | 1,120 | 0.873 | 996 | 0.831 | **1,011** | **0.860** |

*Every payer (households, non-profit bodies, government care and schooling), averages for each person of all ages, EXIOBASE 3 for 2022. Source: `06-simulation/median-lifestyle/q6_payers.py`, with and without `--pwt`.*

**In plain words: taking paid holidays out lowers each peer ratio by 1 to 4 hundredths. The first step had lowered them by 4 to 6 hundredths.**

### 3b. What the same envelope delivers

| Production method | Hours for the anchor life (1,380 × ratio) | Capacity, units | Share of the 66,407 units people want | The same share at the ratio of 2026-10-30 |
|---|--:|--:|--:|--:|
| United States | 1,380 | 56,446 | 85.0% | 85.0% |
| German, at 0.815 | 1,125 | 69,259 | **104.3%** | 101.7% (at 0.836) |
| Japanese, at 0.804 | 1,110 | 70,206 | **105.7%** | 101.7% (at 0.836) |
| French, at 0.849 | 1,172 | 66,485 | **100.1%** | 99.1% (at 0.858) |
| Swedish, at 0.860 | 1,187 | 65,635 | **98.8%** | 97.4% (at 0.873) |

### 3c. The upper edge

| `F` | United States | German and Japanese | French: now, and before (one-day; cumulative) | Swedish: now (one-day; cumulative), and before |
|--:|--:|---|---|---|
| 2 h/day | 1.017 | no edge | **no edge**; before 2.365; 1.653 | **2.247; 1.650**; before 1.823; 1.656 |
| 6 h/day | 0.485 | no edge | **no edge**; before 0.943; 0.562 | **0.903; 0.560**; before 0.755; 0.558 |
| 10 h/day | 0.330 | no edge | **no edge**; before 0.612; 0.342 | **0.587; 0.340**; before 0.496; 0.337 |
| 14 h/day | 0.253 | no edge | **no edge**; before 0.459; 0.246 | **0.440; 0.245**; before 0.374; 0.242 |
| 16 h/day | 0.228 | no edge | **no edge**; before 0.411; 0.217 | **0.394; 0.215**; before 0.336; 0.212 |

**In plain words: the German and Japanese methods have no upper edge, as before. The French method now delivers 100.1% of the wants, so its edge is gone, by one tenth of one percent. The Swedish method delivers 98.8% and keeps an edge, a little higher than before.** The French result turns on 0.1% of capacity, which is far inside the doubt of the ratio itself. Each surplus or shortage is set by the capacity input before a single person is simulated.

### 3d. The lower edge, under the scaling assumption

The essentials baskets are scaled by each peer's ratio (assumption A; nobody has measured a peer's basket).

| | Now, at 0.804 to 0.860 | Before, at 0.836 to 0.873 |
|---|--:|--:|
| Broad basket, hours a year | 664 to 830 | 691 to 842 |
| Broad lower edge at F = 2 | 0.91 to 1.14 | 0.95 to 1.15 |
| Narrow lower edge at F = 2 | 0.57 to 0.77 | 0.59 to 0.78 |

### 3e. The same life by another method

| | Now | Before |
|---|---|---|
| Hours for the anchor life by the four peer methods | 1,110 to 1,187 | about 1,150 to 1,200 |
| How much more of the same life a fixed allowance buys by a peer method | 16% to 24% (1 ÷ 0.860 and 1 ÷ 0.804) | 15% to 20% |
| Break-even at F = 10, French and Swedish | 0.321 and 0.325 | 0.324 and 0.330 |

## 4. The United States anchor of 1,380 hours

- **Its home part does not have the fault.** `06-simulation/median-lifestyle/TRACK1.md` turns jobs into hours with 1,800 hours a job a year. That is an hours-worked figure: the OECD gives 1,810 for the United States in 2022.
- **Its import part uses the hours table as it is.** In the every-payer run, the hours worked abroad for one American went from about 603 to about 588, which is about 3% lower. If the anchor's import part (47% of it) falls by the same share, the anchor goes from 1,380 to about 1,360 hours. **This is an estimate. The import track was not run again.**

## 5. What this does not show

- **Whether hours can be compared between countries at all.** The OECD says that its hours figures are made for comparing years, and calls them unsuitable for comparing the level between countries in one year, because the sources and methods differ ([OECD, Hours worked](https://www.oecd.org/en/data/indicators/hours-worked.html), read on 2026-12-19). Two official sources differ by 7% to 12% on the hours a worker of Sweden, Poland, Austria and Portugal. The UK statistics office reports that the OECD's same-method count puts Germany 6.4% above its official figure for 2016 ([ONS](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/articles/internationalcomparisonsofproductivityicpmethodologyupdates/labourinputmeasurementsfebruary2021)).
- **The peer ratio moved three times in one day:** 0.836, then 0.781, then 0.815 for Germany. Its doubt is at least 3 hundredths. The French result (edge or no edge) lies inside that doubt.
- **Whether the people of a peer country want the same 66,407 units.**
- **A peer's own essentials basket.** The lower edges rest on assumption A.
- **The 85% for the United States method.** It is the one assumed number that every edge rests on.

## 6. Documents that took the repaired ratios

The author chose on 2026-12-19 to replace the ratios in all four. Each passage below now has the figures of section 3.

| Document | Passage |
|---|---|
| `00-strategy/papers/Measurements.md` | "How much of the upper edge is the production method": the ratios in the warning box, the table of four methods, the table of edges, the worked example at F = 6 by the French method, the lower-edge range, and "about 1,150 to 1,200" hours |
| `00-strategy/Aequitas_Objections.md` | The rows "German or Japanese (0.836)", "French (0.858)" and "Swedish (0.873)", and the line on a median life by the German or Japanese method |
| `01-wiki/debit-tolerance.md`, `01-wiki/op-4.md`, `01-wiki/books-never-balance.md` | The sentences that give 0.836 to 0.873 |
| `05-marketing/Marketing_Strategy.md` | The four rows "Ratio 0.836 / 0.858 / 0.873 of US hours" and the scaled anchor |

## 7. Command and seed

```bash
python 06-simulation/essentials-by-category/hours_per_worker.py   # the hours with paid leave taken out; about 4 minutes
python 06-simulation/median-lifestyle/q6_payers.py --pwt          # the hours for each person; about 4 minutes
python 06-simulation/stable-band/stable_band_payers.py --peers "Germany=0.815" "Japan=0.804" "France=0.849" "Sweden=0.860" --floors 2 6 10 14 16
```

Population seed 7 (N = 60,000). Age seeds 11 to 15. M = 100. Grid: ρ from 0.005 to 4.0. Raw output: `PAYERS_PAID_LEAVE_RUN.txt` (the second run; the first run's output is in the history of this file).

## 8. The assumed share of the US method, at the repaired ratios

The Measurements paper has a table of the cumulative upper edge at `F` = 2 for an assumed US share of 70% to 90%. It was run again at the repaired ratios (`stable_band_capshare.py --peers … --caps 0.70 0.75 0.80 0.85 0.90`, output `CAPSHARE_PAID_LEAVE_RUN.txt`). Four outcomes were declared in `PAYERS_DECLARED.md` before the run.

| # | Declared | Result |
|---|---|---|
| S1 | A peer has an upper edge exactly where the assumed share is below its ratio | **HELD** in all 20 cells |
| S2 | Germany's cumulative edge at `F` = 2 and an assumed 80% between 1.54 and 1.65 | **HELD:** 1.553 |
| S3 | At an assumed 70% the cumulative edge at `F` = 2 is between 0.70 and 1.00 for all four | **HELD:** 0.889, 0.859, 0.785, 0.766 |
| S4 | The US control row is as in the earlier runs | **HELD** at 85% (1.017); the other shares were not compared |

| Assumed US share | Japan | Germany | France | Sweden |
|--:|--:|--:|--:|--:|
| 70% | 0.889 | 0.859 | 0.785 | 0.766 |
| 75% | 1.210 | 1.140 | 0.992 | 0.956 |
| 80% | 1.571 | 1.553 | 1.357 | 1.274 |
| 85% | no upper edge | no upper edge | no upper edge | 1.650 |
| 90% | no upper edge | no upper edge | no upper edge | no upper edge |

The lower edge for the broad basket at `F` = 2 is 0.910 to 1.063 for Japan, 0.922 to 1.077 for Germany, 0.961 to 1.122 for France and 0.973 to 1.137 for Sweden. At 70% the band is closed for all four. At 75% it is open for Japan and Germany, closed for Sweden, and for France open at the low end of the basket and closed at the high end. At `F` = 10 and 14 it is open for all four peers at every share.
