# Q6 wider — hours behind a year of consumption, every EXIOBASE region

> **Run date:** 2026-12-22. **Code:** `q6_wider.py`, `q6_wider_checks.py`. **Declared first:** `DECLARED_WIDER.md`. **Data:** EXIOBASE 3, 2022, pxp.
> Averages only. No middle-fifth step. No world total and no world median.

## 1. The question

From request `sr-20261111-extend-q6-payers-py-to-every-exiobase-nation`: *"Extend q6_payers.py to every EXIOBASE nation, so the spread of hours behind a year of consumption can be shown across rich and poor nations. Same basis as the 23 nations already run: EXIOBASE 3, 2022, pxp, hours per person per year, AIC_HOURS = HH + NPISH + GOV_IND."*

## 2. Outcomes declared before the run (`DECLARED_WIDER.md`)

| # | Kind | Declared | Result |
|---|---|---|---|
| D1 | **Level** | 23 old nations reproduce within 0.5 h on all five readings | **Held.** Worst gap 0.0000 h |
| D2 | **Level** | India's AIC_HOURS between 250 and 800 h | **Held.** 618 h |
| D3 | **Level** | Largest ÷ smallest over the 8 named nations between 1.5 and 4 | **Held, near the floor.** 674 h (Brazil) ÷ 428 h (South Africa) = **1.57** |
| D4 | **Level** | Largest ÷ smallest over all 44 nations between 2 and 6 | **Failed.** 3,430 h (Luxembourg) ÷ 428 h (South Africa) = **8.01**. Without Luxembourg: 2,031 h (Ireland) ÷ 428 h = 4.74 |
| D5 | **Level** | Rule flags 0 to 15 of 49 | **Held.** 2 flagged: ES and PL |
| D6 | **Level** | Ireland is an artefact if its h per 1,000 EUR is above 1.5 × the 23-nation median | **Met, narrowly.** 57.6 ÷ 37.5 = **1.54** |
| D7 | Change | Rule flags exactly {ES, PL} among the 23 old nations | **Held** |

## 3. The data-gap rule, declared before the run, applied to all 49 regions

A region is marked **data gap** if the hours worked in its own shops and wholesale (EXIOBASE products 152 to 155) per resident are below 0.25 × the median of the 23 old nations. The median is 106.0 h, so the line is **26.5 h**. Spain (3 h) and Poland (18 h) fall under it. Nothing else does. The lowest others: Hungary 28 h and Belgium 48 h. A second look, shop hours as a share of all home work (reference 11.5%), also lowers Hungary (2.8%). **Hungary is not marked; it sits 1.5 h above the line.**

**Labour rows summed:** the six rows `Employment hours:` (low, medium and high skill, male and female), in million hours. **What is known about informal work:** the project's `TRACK3.md` states that EXIOBASE counts informal and self-employed labour. That was **not checked** for the non-OECD nations. No network was available to read EXIOBASE's own documentation.

## 4. Numbers (hours per person per year; "abroad" is the share of AIC_HOURS worked outside the nation, as `MIDDLE_FIFTH.md` prints it; shop h is hours worked in the region's own shops and wholesale)

Sorted by AIC_HOURS. Populations are in the code. **Populations for the 21 added nations and the 5 regions were typed from memory and are unverified.** Regions are marked REGION.

| | Population M | HH | NPISH | GOV_IND | GOV_COLL | **AIC_HOURS** | Abroad | h per 1,000 EUR | Shop h | Flag |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
| LU | 0.65 | 2666 | 71 | 693 | 264 | **3430** | 98% | 68.9 | 66 | |
| IE | 5.10 | 1781 | 11 | 240 | 33 | **2031** | 99% | 57.6 | 102 | |
| NL | 17.70 | 1165 | 24 | 308 | 148 | **1497** | 78% | 46.3 | 122 | |
| BE | 11.60 | 1151 | 26 | 298 | 111 | **1475** | 81% | 45.8 | 48 | |
| DK | 5.90 | 994 | 26 | 418 | 73 | **1437** | 72% | 35.5 | 123 | |
| CH | 8.80 | 1240 | 64 | 106 | 64 | **1410** | 76% | 27.0 | 108 | |
| GB | 67.00 | 1007 | 9 | 303 | 5 | **1319** | 60% | 36.1 | 100 | |
| US | 333.30 | 1283 | 0 | 0 | 115 | **1283** | 47% | 25.7 | 117 | |
| NO | 5.50 | 872 | 26 | 341 | 106 | **1239** | 62% | 27.8 | 90 | |
| FI | 5.55 | 739 | 82 | 317 | 100 | **1138** | 60% | 34.5 | 79 | |
| CY | 0.92 | 845 | 24 | 254 | 157 | **1123** | 54% | 52.1 | 120 | |
| SE | 10.50 | 832 | 22 | 266 | 115 | **1120** | 62% | 35.2 | 84 | |
| FR | 68.00 | 856 | 24 | 221 | 71 | **1101** | 59% | 40.5 | 108 | |
| AT | 9.00 | 916 | 25 | 136 | 109 | **1077** | 64% | 35.0 | 112 | |
| JP | 125.00 | 862 | 36 | 176 | 106 | **1073** | 36% | 50.2 | 169 | |
| DE | 83.80 | 820 | 22 | 230 | 101 | **1072** | 61% | 34.8 | 98 | |
| AU | 26.00 | 807 | 73 | 182 | 169 | **1062** | 57% | 27.6 | 105 | |
| MT | 0.52 | 766 | 47 | 209 | 94 | **1022** | 84% | 54.1 | 77 | |
| KR | 51.60 | 825 | 49 | 127 | 70 | **1001** | 42% | 57.0 | 138 | |
| LT | 2.80 | 843 | 5 | 123 | 129 | **971** | 59% | 62.3 | 115 | |
| SI | 2.10 | 681 | 123 | 148 | 98 | **951** | 68% | 54.9 | 71 | |
| EE | 1.33 | 667 | 27 | 252 | 83 | **945** | 66% | 54.8 | 45 | |
| TW | 23.30 | 819 | 30 | 79 | 74 | **928** | 64% | 66.4 | 213 | |
| PT | 10.30 | 787 | 33 | 88 | 99 | **908** | 48% | 54.8 | 150 | |
| CA | 38.90 | 676 | 81 | 131 | 114 | **889** | 53% | 27.3 | 124 | |
| ES | 47.80 | 709 | 18 | 154 | 74 | **882** | 55% | 44.2 | 3 | **DATA GAP** |
| SK | 5.40 | 666 | 19 | 195 | 122 | **881** | 62% | 60.4 | 70 | |
| IT | 59.00 | 767 | 4 | 103 | 56 | **875** | 53% | 37.5 | 106 | |
| GR | 10.40 | 703 | 4 | 81 | 112 | **788** | 50% | 51.2 | 145 | |
| LV | 1.88 | 626 | 20 | 135 | 121 | **782** | 46% | 54.6 | 78 | |
| CZ | 10.50 | 581 | 20 | 170 | 106 | **770** | 59% | 50.1 | 79 | |
| PL | 37.70 | 546 | 35 | 131 | 77 | **712** | 39% | 59.2 | 18 | **DATA GAP** |
| **BR** | 215.30 | 445 | 15 | 214 | 68 | **674** | 9% | 109.5 | 185 | |
| RO | 19.00 | 536 | 10 | 119 | 80 | **666** | 36% | 59.9 | 126 | |
| BG | 6.80 | 512 | 3 | 150 | 8 | **665** | 46% | 70.1 | 71 | |
| **RU** | 144.00 | 543 | 21 | 98 | 82 | **662** | 18% | 81.0 | 136 | |
| HR | 3.85 | 467 | 15 | 159 | 87 | **642** | 51% | 48.6 | 115 | |
| HU | 9.70 | 501 | 18 | 106 | 120 | **626** | 55% | 61.4 | 28 | |
| **IN** | 1417.20 | 553 | 28 | 37 | 11 | **618** | 4% | 399.9 | 121 | |
| **MX** | 127.50 | 509 | 53 | 53 | 48 | **615** | 21% | 75.6 | 204 | |
| **TR** | 85.30 | 405 | 2 | 192 | 1 | **600** | 26% | 86.3 | 131 | |
| **CN** | 1412.00 | 429 | 57 | 91 | 110 | **577** | 12% | 105.1 | 121 | |
| REGION WL, Rest of Latin America | 320 | 468 | 5 | 66 | 71 | **539** | 18% | 88.3 | 179 | |
| **ID** | 275.50 | 434 | 38 | 24 | 51 | **496** | 8% | 187.4 | 212 | |
| REGION WF, Rest of Africa | 1350 | 467 | 1 | 26 | 26 | **494** | 4% | 490.3 | 147 | |
| REGION WM, Rest of Middle East | 380 | 442 | 1 | 39 | 80 | **482** | 37% | 95.9 | 114 | |
| **ZA** | 60.40 | 428 | 0 | 0 | 41 | **428** | 22% | 105.9 | 99 | |
| REGION WA, Rest of Asia and Pacific | 1150 | 378 | 10 | 25 | 58 | **413** | 25% | 177.1 | 149 | |
| REGION WE, Rest of Europe | 70 | 284 | 2 | 60 | 39 | **346** | 36% | 76.5 | 59 | |

**In plain words.** Eight nations the author asked for: 428 h (South Africa) to 674 h (Brazil). The rich nations run 770 h (Czechia) to 2,031 h (Ireland), with Luxembourg at 3,430 h. Poorer nations do less measured work behind their consumption, but the gap is far smaller than the gap in spending. Spending per person (EUR) is what separates them, and **hours per 1,000 EUR runs the other way**: 26 h (Switzerland, US) to 69 h (Luxembourg) among rich nations, and 105 h (China), 400 h (India) among poor ones. A euro in India buys about 15 times the hours of a euro in the US. That is a feature of exchange rates and wages, not of the method.

Where the hours are worked: the poor nations' hours are almost all worked at home (India 4% abroad, Brazil 9%). The rich small nations work nearly all of theirs abroad (Ireland 99%, Luxembourg 98%).

## 5. Ireland, 2,031 h: the ten largest product groups

Hours per person per year behind what Irish people consume, by product bought (worked anywhere):

| # | Product | Hours | Share of 2,031 |
|--:|---|--:|--:|
| 199 | Private households with employed persons (domestic staff) | **573.0** | 28% |
| 156 | Hotel and restaurant services | 342.2 | 17% |
| 86 | Plastics, basic | 145.4 | 7% |
| 51 | Food products nec | 101.8 | 5% |
| 56 | Wearing apparel; furs | 89.9 | 4% |
| 160 | Sea and coastal water transport | 73.9 | 4% |
| 90 | Chemicals nec | 59.1 | 3% |
| 158 | Other land transport | 49.6 | 2% |
| 4 | Vegetables, fruit, nuts | 45.2 | 2% |
| 162 | Air transport | 44.4 | 2% |

**Is it a data artefact?** The declared test (h per 1,000 EUR above 1.5 × the 23-nation median) is **met by a hair**: 57.6 against a line of 56.3. So by the rule written before the run, yes. The better evidence is the table. **One product, domestic staff, is 28% of the figure.** Take it out and Ireland reads 1,458 h. That is third highest of the 23, behind the Netherlands (1,497 h) and Belgium (1,475 h). It is no longer an outlier. Of the hours worked anywhere, 99% are worked outside Ireland, and the single largest sector where they are worked is again domestic staff (565 h). Hours worked inside Ireland for Irish consumption are small (ten largest each 7 h or less). Spending is also high: 35,256 EUR a person against 31,791 EUR for the median of the 23.

**Reading:** the large figure comes mainly from a product line where EXIOBASE puts a very large number of hours against a small amount of money, in other regions. That points to the way EXIOBASE fills that sector, and not to Irish people living a 2,031-h life. **This was not checked against EXIOBASE's sources**, so it is a reading and not a finding.

## 6. Limits

1. **Populations are typed from memory** for 21 added nations and 5 regions, **unverified**. Every hours-per-person figure scales with them. The five rest-of-world populations are rough sums (±30% or worse); which countries EXIOBASE puts in each region was not checked. Treat region rows as order of magnitude.
2. **Regions are not nations.** WA, WL, WE, WF, WM are averages over many countries, weighted by EXIOBASE's flows.
3. **Informal work.** EXIOBASE hours include self-employed and informal labour, as `TRACK3.md` says. How well the non-OECD nations' hours are measured was not checked. India's 618 h and the Africa row depend on national labour surveys of unknown quality. The poor-nation hours are likelier to be understated (informal work missed) than overstated.
4. **South Africa and the US show 0 for NPISH and GOV_IND** (ZA: 0 and 0; US: NPISH 0, GOV_IND 0). The same product-split stand-in as `q6_payers.py` is used. A zero looks like EXIOBASE putting these items elsewhere, so ZA's 428 h and the US's 1,283 h may be understated against nations that report them. **ZA is the lowest of the 44, so the largest ÷ smallest spread is partly this.** Not checked.
5. **Government split by product** is a stand-in for the national-accounts split (COFOG), as in `q6_payers.py`. It matters most where governments provide most of the services (Nordic nations; Turkey's GOV_IND of 192 h against GOV_COLL of 1 h looks odd).
6. **Luxembourg (3,430 h, 98% abroad)** is a city-state with a large cross-border workforce and 0.65 million residents. It is not comparable with the others and drives the failed D4. Ireland and Malta share the pattern.
7. **Hours are not welfare.** A nation with fewer hours behind its consumption is not worse off by that figure alone. The figure counts work, not what people get.
8. **One year, one table.** No spread over years or over EXIOBASE versions. The spread across nations is a spread of point readings.
9. **The data-gap rule is per resident.** It cannot see a gap in a poor nation whose shop hours are small for a true reason. Hungary (28 h, shop share 2.8%) sits just above the line; its low value was not examined.
10. **No middle-fifth step.** These are averages. The 1.4 spread by the middle fifth among rich nations is a different measure and must not be compared with the figures here.

## 7. Command

```
python 06-simulation/median-lifestyle/q6_wider.py            # compute, about 4 min
python 06-simulation/median-lifestyle/q6_wider.py --test     # self-tests
python 06-simulation/median-lifestyle/q6_wider_checks.py     # D2 to D6
```
No random numbers; there is no seed.
