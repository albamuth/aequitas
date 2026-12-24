# Employment rows check: farm, fishing, water (EXIOBASE 3, 2022)

## The question
"Check the farm, fishing and water rows of the hours table (tests essentials report 0.14, section 16: US farm hours about 4 times too low, fishing at least 2 times too high, water supply far too low). For every EXIOBASE 3 region ... read the employment rows in persons and in hours for the crop and animal-farming products, fishing, and water collection and supply, and print hours a person. Set the US, Germany, Japan, India, China and Brazil beside the national counts ... Flag every region-row below 1,000 or above 3,000 hours a person. Say for each fault whether it is in the count of people or in the hours each. Declare outcomes before running." (id sr-20261222-check-the-farm-fishing-and-water-rows-of-the)

## Outcomes declared before running ([DECLARED.md](DECLARED.md))
D1 (level) US farm hours a person under 600. D2 (level) US farm persons within 2.03 to 3.39 million. D3 (level) world fishing persons within 30.9 to 92.7 million. D4 (level) EU27 water persons under 203,600. D5 (count) at least 10 of 49 regions with farm hours a person outside 1,000 to 3,000. D6 (level) Germany and Japan farm hours a person both inside the band.

## What came back (full table: [ROWS_RUN.txt](ROWS_RUN.txt))
Farm = the 15 crop and animal products. Hours a person = hours ÷ persons, all six skill-sex rows summed.

| Region | Farm persons | Farm h/person | Fishing persons | Fishing h/person | Water persons | Water h/person |
|---|--:|--:|--:|--:|--:|--:|
| US | 516,700 | 2,125 | 314,700 | 2,125 | 53,800 | 2,109 |
| DE | 494,100 | 2,047 | 9,700 | 2,047 | 44,900 | 1,945 |
| JP | 1,672,700 | 1,913 | 80,700 | 1,913 | 0 | none |
| IN | 187,965,600 | 2,585 | 40,042,600 | 2,585 | 0 | none |
| CN | 130,074,800 | 2,033 | 36,919,900 | 2,033 | 0.2 | 582 |
| BR | 8,320,600 | 1,979 | 8,500 | 1,979 | 0 | none |

| Check against a national count | Table | National count | Ratio |
|---|--:|--:|--:|
| US farm persons | 516,696 | 2,710,000 | 0.19 |
| US farm hours at the table's persons | 1.098 billion h | | |
| US farm hours at 2,710,000 persons x 2,125 h | 5.76 billion h | | 5.2x the table |
| World fishing persons (all 49 regions) | 130,051,000 | 61,800,000 (FAO) | 2.10 |
| EU27 water persons | 282,778 | 407,200 (Eurostat) | 0.69 |

Declared outcomes: **D6 held. D1, D2, D3, D4, D5 failed.**
- D1 failed: US farm is 2,125 h a person, not under 600. (At the national count of 2.71 million it would be 405 h, which is the table's hours divided by the right count. That is a different number and the table does not hold it.)
- D5 failed: **0 of 49 regions** have farm hours a person outside 1,000 to 3,000. Range 1,760 (WF) to 2,585 (India).
- Flags outside the band: 1 row only, **China water, 582 h a person**, from 0.2 persons and 0.11 million hours. It is a rounding sliver, not a row of workers.
- Water row empty (0 persons, 0 hours): 20 of 49 regions, including Japan, India, Brazil, Canada, Korea, Mexico, Russia, Australia, Turkey, Indonesia, South Africa, Greece and all five rest-of-world regions. Water row near empty: China (0.2 persons), UK (0.1 persons), Hungary (700).

## Where each fault sits
| Row | Fault | In people or in hours each |
|---|---|---|
| US farm | 0.19 of the national count | **People.** Hours a person is 2,125, a normal figure. The hours are low only because the count is low |
| World fishing | 2.1 times the FAO count (130 million against 61.8 million) | **People.** India (40.0 million) and China (36.9 million) alone are 76.9 million, more than the whole FAO figure |
| Water, EU27 | 0.69 of Eurostat | **People.** Hours a person is 1,952 |
| Water, 20 regions | Zero | **People** (the row holds nothing; no hours either) |
| Hours each, any row | None found | The hours a person are within 15% between farm and fishing in every region where both exist (largest gap CH, 15%). Hours a person looks like one figure for the whole region, applied to every row |

## What this does not show
1. **It cannot say the count of people in the table is the wrong one.** FAO, USDA and Eurostat each count by their own rule (fishers and fish farmers, farm operators and hired hands, enterprises with water as main activity). A gap of 5x for US farms may be a gap of definition (the table may count full-time equivalents; the national count may include part-year and family workers).
2. **Hours a person nearly equal across rows in each region means this check could not fail on hours.** If the table sets hours as persons times one regional figure, a test of "1,000 to 3,000 h a person" is passed by construction. The band is the request's, and passing it is no evidence the hours are right. The real test of hours is a national hours total, which this run did not have.
3. **It does not test the 2022 reference year of each national count**, nor whether 2.71 million (the report's figure) is the correct US figure.
4. **It reads only the employment satellite**, not the 200x49 product-by-product flows. How the persons were first assigned to rows (by country statistics, by value of output) is not in the files read.
5. **Regions are 49 table regions.** The five rest-of-world regions mix many countries, so no national count applies.
6. **The effect on the report is not computed here.** What the three rows do to the world total of farm hours, or to hours behind food, is a further run.

## Command and seed
`python 06-simulation/employment-rows-check/check_rows.py` (needs numpy; no random numbers, so no seed). Self-tests: `python 06-simulation/employment-rows-check/check_rows.py --test` (7 tests, all pass). Input: `06-simulation/data/exiobase/IOT_2022_pxp.zip`, file `employment/F.txt`.
