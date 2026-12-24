# Results: world hours by category of essentials

**Date:** 2026-12-18

## The question

How many hours of work does the world spend on each category of essentials: food, clothing, buildings, water, sanitation, health, education, transport, energy, materials?

This run counts the hours that are done. It does not count the hours that are needed. The physical side (kilocalories, tonnes, litres) is in [the research note](../../02-research/Data_essentials-labour-by-category.md).

## Declared outcomes

Written in [DECLARED.md](DECLARED.md) before any figure was printed.

| Id | Check | Result |
|---|---|---|
| W1 (level) | World hours between 5.5 and 7.5 trillion | **Fails.** 7.625 trillion |
| W2 (identity) | The bought reading adds to the worked total within 0.1% | Passes |
| W3 (level) | Farm share of world hours between 20% and 45% | Passes, at the edge. 20.4% |

**On W1.** The band came from the figure of about 6.5 trillion hours in older project runs. The source of that figure is not written in the older files, so the cause of the gap is not found. One cross-check agrees with the table: the FAO counts 857 million people in primary farm production in 2019, and the table has 1,859 billion hours in farms, fibres, fishing and forestry, which is 2,170 hours a worker a year. **The cause, found on 2026-12-18 with second sources.** The table's hours match the number of employed people × the usual weekly hours × 52 weeks. Germany: 42.8 million workers × 33.9 hours × 52 = 75 billion hours, and the table has 75.7. The ILO counts 3,448 million employed people in 2022, so 7,625 billion hours are 2,211 hours a worker, or 42.5 a week. With the hours a worker of the national accounts (Penn World Table), six large countries have 3,704 billion hours against 3,888 in the table: the table is 5% higher for the six, and 24% to 32% higher for Japan and Germany, because paid leave is not taken out. The older 6,500 billion would be 1,885 hours a worker, below every large poor country. **So W1's band was wrong and the table's level is about right, with rich countries 10% to 30% too high.** Three rows are wrong against counts of workers: US farms about 4 times too low, fishing at least 2 times too high, water supply far too low. The tables are in section 16 of [the report](../../02-research/Report_essentials-produced-needed-lost.md).

## The numbers

"Worked" is hours worked in the industries of the group. "Bought" is the hours behind the group's products when a final buyer gets them, with the supply chain and a share of shop hours. Billion hours a year, 2022. Hours a person use 8.0 billion people.

| Group | Worked | % | Bought | % | Hours a person |
|---|--:|--:|--:|--:|--:|
| Food: farms | 1,490.7 | 19.6 | 918.4 | 12.0 | 114.8 |
| Food: fishing | 277.4 | 3.6 | 71.5 | 0.9 | 8.9 |
| Food: manufacture | 141.8 | 1.9 | 840.8 | 11.0 | 105.1 |
| Food: hotels and restaurants | 334.3 | 4.4 | 313.4 | 4.1 | 39.2 |
| Clothing: fibres and wool | 66.2 | 0.9 | 1.7 | 0.0 | 0.2 |
| Clothing: textiles, apparel, leather | 212.0 | 2.8 | 310.8 | 4.1 | 38.9 |
| Buildings: construction, all kinds | 692.2 | 9.1 | 1,176.9 | 15.4 | 147.1 |
| Buildings: real estate services | 37.7 | 0.5 | 129.6 | 1.7 | 16.2 |
| Water: collected, purified, distributed | 0.7 | 0.0 | 2.0 | 0.0 | 0.2 |
| Sanitation: waste and sewage treatment | 13.0 | 0.2 | 7.0 | 0.1 | 0.9 |
| Health and social work | 278.7 | 3.7 | 401.1 | 5.3 | 50.1 |
| Education | 346.6 | 4.5 | 408.2 | 5.4 | 51.0 |
| Transport: services | 470.7 | 6.2 | 334.3 | 4.4 | 41.8 |
| Transport: vehicles made | 139.6 | 1.8 | 315.0 | 4.1 | 39.4 |
| Transport: vehicle sale, repair, fuel retail | 406.0 | 5.3 | 318.3 | 4.2 | 39.8 |
| Energy: coal, oil, gas extraction | 52.9 | 0.7 | 36.5 | 0.5 | 4.6 |
| Energy: refining and fuels | 26.3 | 0.3 | 74.3 | 1.0 | 9.3 |
| Energy: electricity, gas, heat | 71.1 | 0.9 | 50.8 | 0.7 | 6.4 |
| Mining: ores, stone, minerals | 3.4 | 0.0 | 3.8 | 0.1 | 0.5 |
| Forestry and wood | 47.7 | 0.6 | 14.3 | 0.2 | 1.8 |
| Materials: paper, chemicals, plastics, glass, cement, metals | 388.6 | 5.1 | 267.3 | 3.5 | 33.4 |
| Machines, electronics, furniture, other goods | 209.1 | 2.7 | 376.6 | 4.9 | 47.1 |
| Tobacco; printed matter | 41.5 | 0.5 | 67.4 | 0.9 | 8.4 |
| Wholesale and retail trade (shared out to goods in "bought") | 696.8 | 9.1 | 0.0 | 0.0 | 0.0 |
| Post and telecommunication; computer services | 181.0 | 2.4 | 167.1 | 2.2 | 20.9 |
| Finance, insurance, renting | 125.5 | 1.6 | 110.9 | 1.5 | 13.9 |
| Research; other business services | 245.6 | 3.2 | 102.4 | 1.3 | 12.8 |
| Public administration and defence | 278.6 | 3.7 | 516.9 | 6.8 | 64.6 |
| Recreation, membership bodies, other services, household staff | 349.0 | 4.6 | 287.6 | 3.8 | 36.0 |
| **World** | 7,624.8 | 100 | 7,624.8 | 100 | 953 |

Farm and fishing hours by region: India 30.5%, rest of Africa 22.7%, China 18.6%, rest of Asia and the Pacific 14.9%, Indonesia 4.5%.

## Food crops: hours for each million kilocalories, by region

Declared checks ([DECLARED.md](DECLARED.md), written before each figure was printed):

| Id | Check | Result |
|---|---|---|
| K1 (level) | World kilocalories in food crops, middle value, between 9.46 × 10^15 and 2.0 × 10^16 | Passes. 1.68 × 10^16. A weak check: the tonnes were seen first |
| K2 (level) | Cereal hours for each million kilocalories: India at least 20 times the United States | Passes (93 against 0.05). **The US farm hours are not reliable**, so this pass shows little. Against Canada (0.34) the ratio is about 270 |
| K3 (cover) | Crop tonnes in cells with no hours: at most 5% | Passes. 2.0% |
| K4 (level) | France: hours with suppliers at least 2 times farm hours | Passes, at the edge. 2.03 |
| K5 (level) | India: hours with suppliers less than 1.3 times farm hours | Passes. 1.19 |

Need: 2,353 kilocalories × 365 × 8.0 billion people = 6.87 × 10^15 kilocalories a year. Food crops grown: 1.68 × 10^16 (band 1.33 to 2.27), which is 2.45 times the need (band 1.94 to 3.30).

| Region | Farm hours, billion | With suppliers, billion | Ratio | Hours for each million kilocalories (band) | Hours for one person's need a year | Whole need at this rate, billion hours |
|---|--:|--:|--:|--:|--:|--:|
| India | 295.0 | 352.5 | 1.19 | 206.8 (155.5 to 235.3) | 177.6 | 1,421 |
| Rest of Africa | 257.1 | 277.8 | 1.08 | 217.2 (163.4 to 279.7) | 186.5 | 1,492 |
| China | 164.5 | 202.7 | 1.23 | 74.4 (52.0 to 86.8) | 63.9 | 511 |
| Rest of Asia and Pacific | 78.7 | 95.2 | 1.21 | 51.7 (39.3 to 66.9) | 44.4 | 355 |
| Indonesia | 54.6 | 57.1 | 1.05 | 41.8 (29.0 to 81.7) | 35.9 | 287 |
| Rest of America | 21.3 | 25.2 | 1.18 | 27.8 (19.8 to 38.9) | 23.9 | 191 |
| Rest of Middle East | 16.2 | 19.8 | 1.23 | 86.2 (58.9 to 101.0) | 74.0 | 592 |
| Brazil | 5.35 | 7.13 | 1.33 | 5.95 (3.9 to 8.6) | 5.1 | 41 |
| Russia | 3.36 | 5.80 | 1.72 | 11.35 (9.5 to 13.1) | 9.7 | 78 |
| Rest of Europe | 3.61 | 4.66 | 1.29 | 9.26 (7.6 to 11.1) | 8.0 | 64 |
| France | 1.01 | 2.04 | 2.03 | 7.27 (6.1 to 8.0) | 6.2 | 50 |
| Germany | 0.69 | 1.30 | 1.87 | 7.14 (5.9 to 7.9) | 6.1 | 49 |
| Canada | 0.25 | 0.97 | 3.91 | 3.65 (3.0 to 4.6) | 3.1 | 25 |
| Australia | 0.28 | 0.91 | 3.31 | 4.11 (3.5 to 4.5) | 3.5 | 28 |
| United States (farm hours not reliable) | 0.49 | 4.25 | 8.72 | 1.99 (1.6 to 2.5) | 1.7 | 14 |
| United States, farm hours × 3.6 (rough repair) | 1.78 | 5.54 | 3.11 | 2.60 (2.1 to 3.2) | 2.2 | 18 |
| **World** | 931.3 | 1,098.3 | 1.18 | 65.3 (48.4 to 82.5) | 56.1 | 448 |

World, by crop product (farm hours alone): paddy rice 40.3 hours for each million kilocalories, wheat 28.8, other cereals 6.4, vegetables with fruit, nuts, roots and pulses 339.1, oil seeds 19.4, sugar crops 33.7. Hours with farm animals: 463.2 billion. Fishing: 277.4 billion.

**Two faults in the table that this run found.** US farm hours are 0.33% of US hours (Canada 1.1%, Germany 1.3%, France 2.7%), which is too low: the US Department of Agriculture counts 1.2% of US jobs on farms. With farm hours multiplied by 3.6 the US figure is 2.6 hours for each million kilocalories with suppliers, near Canada's 3.65. That repair is rough. The split of a region's farm hours between crops gives odd results, so only the sum over food crops is used for a region.

## The food balance, 2022 (FAO food balance sheets)

Declared checks ([DECLARED.md](DECLARED.md)):

| Id | Check | First rule | Second rule |
|---|---|---|---|
| B1 (level) | World food supply between 2,925 and 3,045 kilocalories a person a day | Passes. 3,003 | the same |
| B2 (identity) | World: uses equal domestic supply within 1% of tonnes | Passes. 0.02% | the same |
| B3 (identity) | The run's food sum equals the FAO grand total within 0.5% | Passes. 3,003 against 3,003 | the same |
| B4 (level) | World crops produced inside 1.33 to 2.27 × 10^16 kilocalories | Passes. 1.39 × 10^16 | Passes. 1.59 × 10^16 |
| B5 (level) | World feed share of plant end uses between 20% and 45% | Passes. 27.1% | Passes. 27.2% |
| B6 (level) | US crops produced between 14,200 and 21,700 kilocalories a person a day | **Fails. 11,819** | Passes. 15,560 |
| B7 (identity, added with the second rule) | World plant balance closes within 1% of crops produced | | Passes. 0.01% |

**The failure and the change.** The first rule turned every tonne into kilocalories with the item's food energy in the same country. That gave whole maize the energy of maize flour: 2,706 kilocalories a kilogram in the US, against 3,560 for the grain that animals and fuel plants use. The second rule uses the FAO's food kilocalories for food and the raw crop's energy (FAO handbook, annex I) for every other use. **B4, B5 and B6 on the second rule were run after the method changed, so they are weaker checks.** The first output is kept in `FOOD_BALANCE_RUN_first_rule.txt`.

Kilocalories a person a day:

| Line | World | United States |
|---|--:|--:|
| Crops produced | 5,434 | 15,560 |
| Net exports of plant products | −122 | 2,842 |
| Added to stocks | 74 | −291 |
| Plant food | 2,468 | 2,827 |
| Feed | 1,494 | 4,312 |
| Non-food uses | 726 | 3,352 |
| By-products of processing and conversion loss | 406 | 1,752 |
| Losses before the shop | 268 | 604 |
| Seed | 127 | 175 |
| Animal products produced | 652 | 1,650 |
| Animal food | 529 | 1,101 |
| Food supply, all items | 3,003 | 3,930 |
| Crops produced ÷ need of 2,353 | 2.31 | 6.61 |

Eight more countries are in `FOOD_BALANCE_RUN.txt`.

## Work hours on each line of the food balance

Declared checks ([DECLARED.md](DECLARED.md), with the three conventions):

| Id | Check | Result |
|---|---|---|
| H1 (identity) | Hours on all lines add to the crop hours within 0.1% | Passes. 1,203.1 against 1,203.1 billion |
| H2 (level) | Six largest regions: FAO crop kilocalories inside the EXIOBASE band ±10% | Passes. All six |
| H3 (level) | World share of crop hours on "food for people" between 50% and 80% | Passes. 67.7% |
| H4 (level) | World hours above the need, share of food hours bought, between 5% and 21.6% | Passes. 18.0% |

World crop hours with suppliers, seven crop products (coffee, tea and spices included): 1,203.1 billion.

| Line | Billion hours | % of hours | % of kilocalories |
|---|--:|--:|--:|
| Food for people | 814.7 | 67.7 | 44.4 |
| Animal feed | 133.7 | 11.1 | 27.0 |
| By-products (mostly feed) | 72.4 | 6.0 | 7.4 |
| Fuel and industry | 66.7 | 5.5 | 13.7 |
| Lost before the shop | 77.8 | 6.5 | 4.8 |
| Seed | 29.4 | 2.4 | 2.3 |
| Other (stocks, tourists, residuals) | 8.4 | 0.7 | 0.3 |

Animal farm hours 463.2 billion; fishing 277.4 billion; fibre crops (not food) 69.0 billion.

Food above the need of 2,353 kilocalories, by buying region: hours behind all food bought 1,849.9 billion; above the need 332.3 billion (18.0%). China 105.1, India 53.6, rest of Asia and Pacific 30.1, rest of Africa 26.6, United States 16.0, Indonesia 14.8. Hotels and restaurants 313.4 billion, of which 76.5 above the need. The tables by crop and by region are in `FOOD_HOURS_BY_LINE_RUN.txt`.

## Water, energy, materials and land (the table's physical accounts)

`physical_accounts.py` adds up the physical accounts of EXIOBASE 3 for 2022. No check was declared; these are sums of the table's own rows.

| Account | World, 2022 |
|---|---|
| Materials extracted | 99.7 billion tonnes: non-metallic minerals 47.03; fossil fuels 15.92; metal ores 10.07; primary crops 9.65; crop residues 8.05; grazed biomass 6.41; forestry 2.49; fishery 0.08 |
| Water used up from rivers and wells (blue) | agriculture 1,072 cubic kilometres; manufacturing 71; electricity 30 |
| Rain water used by crops (green) | 7,881 cubic kilometres |
| Water withdrawn | electricity 1,502 cubic kilometres; manufacturing 319 (materials industries 213, food manufacture 54, clothing 26, machines and other goods 22) |
| Land | cropped 11.50 million square kilometres; fallow cropland 4.03; pasture 31.10; forest 40.34; built on 0.64 |
| Final energy used directly by homes and private cars | 111.6 exajoules |

**Rows that are empty in this file.** Energy use by industries (every industry cell is zero), water for homes, water for livestock. They cannot be used.

## Unpaid work by country, and paid hours by the region that buys

Declared checks ([DECLARED.md](DECLARED.md)):

| Id | Check | Result |
|---|---|---|
| U1 (level) | India: unpaid hours between 0.5 and 1.5 times paid hours | Passes. 0.81 |
| U2 (level) | Ten countries together: unpaid hours between 2,000 and 4,500 billion | Passes. 3,306 billion |
| P1 (identity) | Hours over all buying regions add to the world total within 0.1% | Passes. 7,624.8 against 7,624.8 billion |
| P2 (level) | United States, hours a person a year, between 1,398 and 2,100 | Passes. 1,695 |
| P3 (level) | Clothing hours a person: United States at least 2 times India | Passes. 111 against 41 |
| P4 (level) | Population of all regions within 1% of 7,993 million | **Fails. 7,903 million** |

**On P4.** The FAO food balance sheets have no row for some countries. Their 90 million people (1.1%) are in the world row (7,993 million) and in no country row. The world's hours a person divide by the world row, because the hours cover the whole world. The regions divide by the sums of their own rows. So the hours a person for the "rest of" regions are a few percent too high. The named countries are not affected.

Unpaid work: the ten countries have 3,306 billion unpaid hours and 4,296 billion paid hours a year (ratio 0.77). An adult does 766 (Brazil) to 1,310 (Mexico) unpaid hours a year. The country table is in `UNPAID_RUN.txt`.

Paid hours behind what one person gets in a year: United States 1,695; Japan 1,582; Germany 1,538; European Union 1,377; China 1,109; world 954; Brazil 914; India 892; Indonesia 790; Africa outside South Africa 712. Hours worked for each person: United States 972, Germany 900, India 1,036. The table by category is in `BUYER_RUN.txt`.

## The hours table with paid leave taken out

Declared checks ([DECLARED.md](DECLARED.md)):

| Id | Check | Result |
|---|---|---|
| L0 (input) | No added hours row is a part of another added row | Passes. Six rows, by skill and sex |
| L1 (identity) | Corrected hours behind final purchases add to corrected hours worked within 0.1% | Passes. 7,311.8 against 7,311.8 billion |
| L2 (level) | People employed in the table, world, between 3,100 and 3,800 million | Passes. 3,430 million; the ILO counts 3,448 |
| L3 (level) | Germany, corrected hours, between 52 and 63 billion | Passes. 57.3 |
| L4 (level) | World, corrected hours, between 6,860 and 7,625 billion | Passes. 7,312 |
| L5 (level) | United States, gets ÷ works, between 1.75 and 2.10 | Passes. 1.79 |
| L6 (level) | Germany, gets ÷ works, between 1.75 and 2.20 | Passes. 1.96 |

**Inputs.** Measured: hours and people employed by industry and region (EXIOBASE 3). Published: hours a worker a year for 44 countries (Penn World Table 11.0). Assumed: one factor for every industry of a country; the five "rest of" regions keep the table's hours.

**The factors.** Hours a worker a year in the table against the national accounts, and the factor: Germany 1,771 against 1,340 (0.76); France 1,867 and 1,492 (0.80); Japan 2,046 and 1,652 (0.81); United Kingdom 1,827 and 1,529 (0.84); India 2,727 and 2,430 (0.89); United States 1,988 and 1,790 (0.90); Indonesia 2,071 and 1,956 (0.94); Brazil 2,028 and 2,000 (0.99); Russia 2,038 and 2,080 (1.02); China 2,261 and 2,339 (1.03). The lowest factors are Mexico 0.73 (2,262 and 1,640) and Turkey 0.77 (2,286 and 1,759). The 44 named countries go from 5,082 to 4,769 billion hours (6.2% lower). The world goes from 7,625 to 7,312 billion (4.1% lower). All 49 rows are in `HOURS_PER_WORKER_RUN.txt`.

**Hours a person gets, hours worked for each person, and the ratio** (the table as it is → with leave taken out):

| Region | Gets | Works | Gets ÷ works | Worked outside the region |
|---|--:|--:|--:|--:|
| United States | 1,695 → 1,565 | 972 → 875 | 1.74 → 1.79 | 49% |
| European Union | 1,377 → 1,242 | 863 → 727 | 1.59 → 1.71 | 51% |
| Germany | 1,538 → 1,335 | 900 → 681 | 1.71 → 1.96 | 64% |
| Japan | 1,582 → 1,380 | 1,098 → 886 | 1.44 → 1.56 | 43% |
| China | 1,109 → 1,138 | 1,172 → 1,212 | 0.95 → 0.94 | 12% |
| Brazil | 914 → 900 | 933 → 920 | 0.98 → 0.98 | 11% |
| Indonesia | 790 → 748 | 1,001 → 946 | 0.79 → 0.79 | 9% |
| India | 892 → 798 | 1,036 → 923 | 0.86 → 0.86 | 5% |
| Africa outside South Africa | 712 → 711 | 804 → 804 | 0.89 → 0.88 | 5% |
| World | 954 → 915 | 954 → 915 | 1.00 | |

The table by category is in `BUYER_PWT_RUN.txt`.

**What it does not show.** Mexico's factor rests on a Penn World Table figure (1,640 hours) that is far below Mexico's figure in other sources; it was used as it is, because the rule is the same for every named country. The category shares of world hours (`categories.py`) were not run again with these hours.

## Mexico repaired, and every hours figure with paid leave taken out (2026-12-19)

**The figures in this section were made with the first paid-leave step, which a test later the same day withdrew. The next section has the repaired figures.** The checks of this section were passed as written.

**Every declared check passed.** The declaration is the last section of `DECLARED.md`.

| Id | Check | Result |
|---|---|---|
| L0 to L3 | As in the run above | pass: 6 hours rows; bought = worked (7,346.2 billion); 3,430 million people employed; Germany 57.3 billion |
| M1 | Mexico's factor between 0.98 and 1.00 | **pass:** 0.993 |
| M2 | World hours between 7,340 and 7,352 billion | **pass:** 7,346 |
| M3 | World hours for each person a year between 928 and 931 | **pass:** 930 |
| M4 | United States, gets ÷ works, between 1.78 and 1.83 | **pass:** 1.81 |
| M5 | Germany 57.3 billion; ratio between 1.95 and 1.98 | **pass:** 57.3 and 1.96 |
| F1 | Crop hours with suppliers between 1,130 and 1,203 billion | **pass:** 1,161 |
| F2 | Share of crop hours on "food for people" between 66% and 70% | **pass:** 67.4% |
| F3 | Hours behind food above the need between 290 and 332 billion | **pass:** 323 |
| F4 | Hours to grow one person's food energy: Canada 2.5 to 3.5; Africa outside South Africa 184 to 188 | **pass:** 3.1 and 186 |
| C1 | No category's share of hours worked moves by more than 1.0 point | **pass:** the largest move is 0.2 points (health and social work) |
| C2 | The ten essentials between 77.5% and 79.5% of the hours behind final purchases | **pass:** 78.4% |

**Inputs.** Measured or published: the Penn World Table hours a worker (all 44 values compared again with the source on 2026-12-19; all match) and the OECD hours a worker for 37 of the 44 countries. A rule of this run: where the two differ by more than 10%, the OECD figure is used. Assumed, as before: one factor for a whole country; the five "rest of" regions keep the table's hours.

**What the second source showed.** For 36 countries the two sources are within 3%. The furthest are Japan (1,652 against 1,607), Australia (1,588 against 1,626) and Canada (1,724 against 1,693). **Mexico: 1,640 in the Penn World Table, 2,246 in the OECD series, 2,262 in the table itself.** Mexico was repaired with the OECD figure. Turkey's Penn World Table figure (1,759 for 2022) agrees with the OECD's (1,732 for 2021).

| Result | With paid leave out and Mexico repaired | Earlier run (Mexico at 1,640) | The table as it is |
|---|--:|--:|--:|
| World hours, billion | 7,346 | 7,312 | 7,625 |
| The 44 named countries, billion | 4,804 | 4,769 | 5,082 |
| Hours for each person a year | 919 | 915 | 954 |
| United States: gets, works, ratio | 1,585; 875; 1.81 | 1,565; 875; 1.79 | 1,695; 972; 1.74 |
| Germany: gets, works, ratio | 1,336; 681; 1.96 | 1,335; 681; 1.96 | 1,538; 900; 1.71 |
| Crop hours with suppliers, billion | 1,161 | not run | 1,203 |
| Food for people; feed and by-products; lost; fuel and industry; seed and other, billion | 783; 201; 76; 65; 37 | not run | 815; 206; 78; 67; 38 |
| All food bought; of it above the need, billion | 1,778; 323 (18.2%) | not run | 1,850; 332 (18%) |
| Ten countries: unpaid, paid, unpaid ÷ paid | 3,306; 4,087; 0.81 | 3,306; 4,053; 0.82 | 3,306; 4,296; 0.77 |

**In plain words: the repair of Mexico adds 34 billion hours, 0.5% of the world total. Taking paid leave out lowers every hours figure by about 4% and moves no category's share by more than 0.2 points.**

**The scripts.** `categories.py`, `food_hours_per_kcal.py`, `food_chain_rates.py`, `food_hours_by_line.py` and `unpaid_work.py` take `--pwt`, which reads `world_hours_pwt_result.json` and writes `*_pwt_result.json`. The outputs are `CATEGORIES_PWT_RUN.txt`, `FOOD_PWT_RUN.txt`, `FOOD_CHAIN_PWT_RUN.txt`, `FOOD_LINES_PWT_RUN.txt`, `UNPAID_PWT_RUN.txt`, `BUYER_PWT_RUN.txt` and `HOURS_PER_WORKER_RUN.txt`. The script's own checks pass under `--pwt` (K1 to K5, H1 to H4, U1, U2, P1, L5, L6).

**The report's sums.** `check_report_sums.py` re-adds 56 sums that the report states. All 56 hold (`REPORT_SUMS_CHECK.txt`).

**What it does not show.** Whether the OECD figure for Mexico is right. Any second source for China, India, Brazil, Russia, Indonesia, South Africa and Taiwan, which the OECD series does not have. The faults of single rows (US farms, fishing, water supply) stay.

## The test against the national accounts' total hours, and the repaired step (2026-12-19)

**The author asked for a test of the hours against a second kind of source.** The test and its pass rule were written in `DECLARED.md` before the data were read.

**The second source.** Total hours worked and persons employed in the national accounts for 2022: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a10_e/default/table?lang=en) (`nama_10_a10_e`, total economy, domestic concept) for 29 European countries; the OECD productivity database (measures HRSTO and EMP) for 18 countries. Also read: an article of the [UK Office for National Statistics](https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/articles/internationalcomparisonsofproductivityicpmethodologyupdates/labourinputmeasurementsfebruary2021) on the OECD's same-method count, and the [OECD's own caution](https://www.oecd.org/en/data/indicators/hours-worked.html) that its hours levels are unsuitable for comparing countries.

| # | Check | Result |
|---|---|---|
| T1 | Germany's total-hours factor between 0.79 and 0.83 | **HELD:** 0.813 (61.5 billion hours against 75.7) |
| T2 | A factor is supported if it is within 0.03 of the total-hours factor | **NOT SUPPORTED in 18 of 29 European countries** (248 of 402 billion table hours). The step left 84% of the table's hours for the 29; the national accounts' totals are 89%. United States: 0.900 in use, 0.864 by the totals |
| T3 | The national accounts count more workers than the table in Germany | **HELD:** 45.6 million against 42.7 million |

**The cause.** The first step multiplied the table's hours by (hours a worker of the national accounts ÷ the table's hours a worker). The national accounts' hours a worker belong to the national accounts' own count of workers, which is larger than the table's count in most European countries and smaller in the United States.

**The repaired step.** Corrected hours = hours a worker × the national accounts' count of workers, where that count is within 10% of the table's count (33 countries). Elsewhere the table's count is used (Greece, Luxembourg, Cyprus, Mexico; and China, India, Brazil, Russia, Indonesia, South Africa, Taiwan, whose count was not read). The 10% limit is a rule of the run.

| # | Declared before the run | Result |
|---|---|---|
| H1 | Germany's factor between 0.80 and 0.82 | **HELD:** 0.808 |
| H2 | The United States' factor between 0.855 and 0.875 | **HELD:** 0.865 |
| H3 | World hours between 7,330 and 7,380 billion | **HELD:** 7,344 |
| H4 | Peer ratio Germany ÷ United States between 0.80 and 0.85 | **HELD:** 0.815 |
| H5 | Germany's middle fifth between 930 and 990; the Netherlands' between 1,380 and 1,440 | **HELD:** 935 and 1,388 |
| H6 | Open: do the French and Swedish methods have an upper edge | France no (capacity 100.1% of wants); Sweden yes (98.8%) |
| L0 to L3, M1 and every script's own checks | | pass |

| Result | The table as it is | First step (now withdrawn) | **Repaired step** |
|---|--:|--:|--:|
| World hours, billion | 7,625 | 7,346 | **7,344** |
| Germany, billion hours; factor | 75.7 | 57.3; 0.757 | **61.1; 0.808** |
| United States, billion hours; factor | 331.9 | 298.9; 0.900 | **287.1; 0.865** |
| Japan, billion hours; factor | 137.2 | 110.8; 0.808 | **113.2; 0.825** |
| Germany: gets, works, ratio (hours a person a year) | 1,538; 900; 1.71 | 1,336; 681; 1.96 | **1,370; 727; 1.88** |
| United States: gets, works, ratio | 1,695; 972; 1.74 | 1,585; 875; 1.81 | **1,554; 841; 1.85** |
| Ten countries: paid hours, billion; unpaid ÷ paid | 4,296; 0.77 | 4,087; 0.81 | **4,078; 0.81** |
| Germany: unpaid ÷ paid | 1.11 | 1.46 | **1.37** |
| Crop hours; food above the need, billion | 1,203; 332 | 1,161; 323 | **1,161; 323** |

**In plain words: the world figures do not move. The country figures do. The first step took 5 points too much out of Germany and 4 points too little out of the United States.**

**What it does not show.** Whether the national accounts' count of workers is right for each country. Whether hours a worker can be compared between countries: the OECD says its levels are not made for that, and two official sources differ by 7% to 12% for Sweden, Poland, Austria and Portugal.

## Figures for one person and one day

`per_person_per_day.py` measures nothing new. It reads the saved results above and divides them by people and by the 365 days of a year. It also converts a few published totals (water, energy, materials) to one person and one day; each total is a named constant in the script. No outcome was declared before it, because it is a change of unit. Its three arithmetic checks (D1 to D3) pass: the categories add to each region's total, the world gets what it works, and hours a person × people = 7,344 billion.

| Figure | Result |
|---|---|
| World paid work, for each person each day | 2 h 31 min (919 hours a year) |
| Of it, the ten essentials | 1 h 59 min, 78.5% |
| For each person in work | 2,141 hours a year, 41 a week |
| Germany: gets and works, each person each day | 3 h 45 min and 2 h 00 min |
| India: gets and works | 2 h 11 min and 2 h 32 min |
| Ten countries, each adult each day: unpaid and paid work | 2 h 48 min and 3 h 27 min |
| The ten countries' paid hours with paid leave taken out | 4,078 billion (4,296 in the table as it is) |
| Germany, each adult each day: unpaid and paid | 3 h 09 min and 2 h 18 min |
| Missing teachers and health workers (55 million) | 1 worker in 62 |

The full output is `PER_DAY_RUN.txt`. The paper that uses it is `02-research/Report_essentials-for-readers.md`.

**A limit.** The paid hours for each adult use the paid-leave factors. Mexico's factor uses the OECD figure.

## Farming, fishing and forestry against the national count

`agriculture_rows.py` adds the three rows of the table as it is (paid leave not taken out). The national count (ILO, 2022) holds the three together, so only the sum can be compared with it. No outcome was declared before this run.

| Millions of people | Farming | Fishing | Forestry | Sum | National count | Sum ÷ count |
|---|--:|--:|--:|--:|--:|--:|
| United States | 0.517 | 0.315 | 1.876 | 2.71 | 2.71 | 1.00 |
| India | 188.0 | 40.0 | 3.5 | 231.5 | 232.2 | 1.00 |
| China | 130.1 | 36.9 | 1.1 | 168.1 | 177.8 | 0.95 |
| World | 752.4 | 130.1 | 11.2 | 893.7 | 922.9 | 0.97 |

**In plain words: the table has about the right number of people, and probably puts many of them in the wrong row.** US forestry has 3.6 people for each person in farming; Canada has 0.3 and Germany 0.05. The US forestry row holds 4.0 billion hours.

**What it does not show.** That the extra people in forestry and fishing are farm workers. Whether the match is independent: the table's makers probably used the same labour statistics. Whether the national count is complete.

## What it does not show

1. **Hours needed, as one figure.** The run gives hours for each kilocalorie by region. The hours that the needed food takes depend on which method is used.
6. **Animal products, fish, and everything after the farm gate** are outside the kilocalorie count.
2. **Homes.** Construction is one row for homes, offices, roads and factories.
3. **Unpaid work.** Carrying water, cooking, and care at home are outside the table.
4. **Two rows that are wrong.** Fishing (277 billion hours) is at least 2 times too high. Water supply (0.7 billion hours) is far too low for the world. The check is the run `employment-rows-check`.
5. **The level of the world total.** See W1.

## Command and seed

```
python world_hours.py          # about 3 minutes; writes world_hours_result.json
python world_hours.py --test   # W1, W2, W3
python categories.py           # the table above
python categories.py --test    # every product is in one group, names agree, rows add up
python food_hours_per_kcal.py          # crop kilocalories and farm hours by region; --test for K1 to K3
python food_chain_rates.py             # the table with suppliers; --test for K4, K5
python -I cut_fbs_2022.py              # cuts the 2022 rows from the FAO bulk file (see the file's header)
python -I food_balance.py              # the food balance; --test for B1 to B7
python -I food_hours_by_line.py        # hours on each line; --test for H1 to H4
python physical_accounts.py            # water, energy, materials, land
python unpaid_work.py                  # unpaid work by country; --test for U1, U2
python -I hours_by_buyer.py            # paid hours by buying region; --test for P1 to P4
python hours_per_worker.py             # about 4 minutes; writes world_hours_pwt_result.json; --test for L0 to L4
python -I hours_by_buyer.py --pwt      # the same table with leave taken out; --test for P1, L5, L6
python per_person_per_day.py           # figures for one person and one day, from the saved results; --test for D1 to D3
python food_hours_per_kcal.py --pwt    # the food scripts, categories.py and unpaid_work.py take --pwt: hours with paid leave taken out
python check_report_sums.py            # re-adds 56 sums that the report states
```

No random numbers are used, so there is no seed. Outputs: `WORLD_HOURS_RUN.txt`, `CATEGORIES_RUN.txt`, `FOOD_RUN.txt`, `FOOD_CHAIN_RUN.txt`.

## Hours by food group, a range for the food above the need, hunger inside a region, and 400 g of fruit and vegetables (2026-12-22)

**The question.** The report puts the hours behind food above the need (323 billion a year) beside the hours of the missing teachers and health workers (110 billion). The author rejected the comparison, for three reasons. (a) Vegetables and fruit take far more work for each kilocalorie than grain, sugar and oil, so food above the need made of cheap calories has fewer hours behind it. (b) Farming in poor regions takes many hours, and a region's average hides hungry people. (c) US farm hours in the table are too low. This run measures what the data on this computer can say about each.

**Terms used in this section.**

- **Hours** are hours worked with paid leave taken out, with suppliers: the farm's own hours plus the hours of the people who made its fuel, fertiliser and machines (`world_hours_pwt_result.json`).
- **Need** is 2,353 kilocalories a person a day. **Supply** is the food that reaches the shop (FAO food balance sheets, 2022).
- **Food above the need** in a region is supply minus need. It is the food that would be left over if food were shared out evenly inside the region.
- **The roots-to-fruit product.** The hours table (EXIOBASE 3) has one product, "Vegetables, fruit, nuts", for roots, pulses, nuts, vegetables and fruit. It cannot say how the hours split inside it.

Script `food_groups.py`; transcript `FOOD_GROUPS_RUN.txt`; result `food_groups_result.json`. The run takes about 2 seconds. Its ten self-tests (S0 to S9) pass.

### Declared outcomes

Declared in `DECLARED.md` before the run. *Weak* checks rest on figures that were seen before.

| Id | Check | Result |
|---|---|---|
| FG1 | Groups add to each region's food hours and food supply within 0.1% | **HELD.** No region off |
| FG2 | Today's convention gives 322.7 to 323.7 billion hours | **HELD.** 323.2 |
| FG3 | FAO tonnes grown within 10% of the table's tonnes, world, four crop groups | **HELD.** FAO ÷ table: cereals 0.98, roots-to-fruit 1.01, oil crops 1.01, sugar crops 1.00. By region the gap is larger: oil crops 1.21 in China and India, cereals 1.20 in Brazil and 0.88 in the US |
| FG4 (*weak*) | World cereals, 15 to 45 hours for each million kilocalories | **HELD.** 26.0 |
| FG5 (*weak*) | World roots-to-fruit, 250 to 500; ratio to cereals 5 to 20 | **HELD.** 362.0; ratio 13.9 |
| FG6 | Roots-to-fruit takes at least 3 times the hours of cereals for each kilocalorie, in 5 or more of 6 regions | **HELD in all 6.** India 4.8 (597.6 against 123.8), Brazil 14.2, EU 16.0, US 19.8, China 21.1, Africa outside South Africa 23.7 |
| FG7 (size) | Cheapest calories first, world: 80 to 200 billion hours | **HELD.** 99.1 |
| FG8 | Cheapest first, China: 20% to 60% of China's 107.8 | **HELD.** 41.0, 38% |
| FG9 | Costliest first, world: 450 to 900 billion | **FAILED.** 958.2. Fish (2,430 hours for each million kilocalories, world) and meat (459) are dearer than expected; the fishing hours are known to be too high |
| FG10 | A reserve for the people below the need, taken from the others, leaves supply minus need as it is (within 0.5%) | **HELD.** Gap 0.0000% for every supply and spread tested |
| FG11 (*weak*) | Reserve of 400 kilocalories, today's mix: 100 to 170 billion | **HELD.** 128.9 |
| FG12 (size) | Reserve of 400, cheapest first: 25 to 90 billion | **HELD.** 47.6 |
| FG13 | Spread 0.30: supply at which 2.5% get less than 1,800 kilocalories, 3,330 to 3,350 | **HELD.** 3,341 |
| FG14 (size) | 400 g of fruit and vegetables, hours a person a year: India 25 to 120 under both conventions; EU below 15; world 15 to 80 under T | **HELD.** India 60.4 (T) and 28.8 (K); EU 6.8 and 4.1; world 31.5 |
| FG15 (*weak* for the world) | At the shop: Africa outside South Africa below 400 g a day; world 400 g or more | **HELD.** 360 g and 646 g |

**Two additions after the run, not declared.** (1) Product 51 ("food products nec") spread over all eleven groups, because the run showed that it holds milk and egg hours too. (2) Each region's crop hours split between crop products by euros of output, because the run showed cells of the table with almost no hours.

### 1. Hours for each kilocalorie and each kilogram, where the crop is grown

Hours for each million kilocalories of crop grown, and minutes for each kilogram (in brackets). Crop hours with suppliers ÷ FAO tonnes and kilocalories grown.

| Region | Cereals | Roots-to-fruit | Oil crops | Sugar crops | Roots-to-fruit ÷ cereals |
|---|--:|--:|--:|--:|--:|
| World | 26.0 (5.1) | 362.0 (13.0) | 31.2 (5.1) | 35.3 (0.7) | 13.9 |
| United States, as in the table | 1.3 (0.3) | 25.3 (0.9) | 1.9 (0.4) | 2.0 (0.1) | 19.8 |
| United States, farm hours × 3.6 | 1.4 (0.3) | 42.8 (1.6) | 2.2 (0.4) | 2.5 (0.1) | 30.7 |
| European Union (27) | 5.4 (1.1) | 86.1 (2.8) | 9.9 (2.2) | 4.9 (0.2) | 16.0 |
| China | 18.2 (3.6) | 383.9 (8.3) | 60.5 (13.8) | 313.1 (6.2) | 21.1 |
| India | 123.8 (22.8) | 597.6 (24.8) | 124.8 (25.2) | 53.1 (1.0) | 4.8 |
| Africa outside South Africa | 19.8 (4.0) | 468.5 (26.1) | 106.6 (17.9) | 96.5 (1.8) | 23.7 |
| Brazil | 2.8 (0.6) | 40.4 (1.6) | 7.8 (1.5) | 1.0 (0.0) | 14.2 |

World crop hours behind these figures: cereals 261.4 billion, roots-to-fruit 676.5 billion, oil crops 93.9 billion, sugar crops 26.7 billion. Example: the world grew 3,131 million tonnes of roots, pulses, nuts, vegetables and fruit, with 676.5 billion hours. That is 676.5 ÷ 3,131 = 0.216 hours, or 13.0 minutes, a kilogram.

**Inside the roots-to-fruit product.** Two conventions, neither a measurement. **K:** every part has the same hours for each kilocalorie. **T:** every part has the same hours for each kilogram.

| Region | Vegetables, K | Vegetables, T | Fruit, K | Fruit, T |
|---|--:|--:|--:|--:|
| World | 362 (4.8) | 980 (13.0) | 362 (10.4) | 453 (13.0) |
| European Union (27) | 86 (1.1) | 214 (2.8) | 86 (2.4) | 99 (2.8) |
| China | 384 (5.0) | 636 (8.3) | 384 (10.0) | 319 (8.3) |
| India | 598 (8.3) | 1,783 (24.8) | 598 (17.1) | 866 (24.8) |
| Africa outside South Africa | 469 (6.3) | 1,956 (26.1) | 469 (16.2) | 755 (26.1) |

Hours for each million kilocalories; minutes for each kilogram in brackets. Under T, pulses and nuts become cheap (world 66 hours for each million kilocalories) and vegetables dear (980, which is 38 times cereals).

**The table's split between crops is uneven.** Farm hours for each 1,000 euros of output, by crop product, show cells with almost no hours. China's wheat: 0.0 (China's other crops: 105 to 229). Africa outside South Africa's other cereals: 7.6 (its roots-to-fruit: 910; its wheat: 493). Brazil's sugar crops: 9.8 (its other crops 29 to 154). Every US crop: 0.3 to 3.8. If each region's crop hours are split by euros of output instead (not declared), the ratio of roots-to-fruit to cereals is 3.5 in India (509.8 against 144.6), 5.1 in Brazil, 7.1 in Africa outside South Africa (424.6 against 60.2), 10.3 in the world (331.4 against 32.1), 15.4 in China, 16.6 in the EU and 17.5 in the US.

**In plain words.** Objection (a) holds in the table. For each kilocalorie, the roots-to-fruit product takes 3.5 to 24 times the hours of cereals in every region measured, and 10 to 14 times in the world, whichever split is used. The table cannot say how much of that is vegetables and fruit, and how much is roots and pulses.

### 2. A range for the hours behind the food above the need

**Where the food is bought.** Each region's food hours (farm, factory, transport, shop; 1,778 billion for the world) are split into eleven groups: cereals; roots-to-fruit; oil crops and oils; sugar crops and sugar; coffee, tea, cocoa and spices; meat; eggs and other animal products; milk; fish; drinks; food products not named elsewhere. Each group's kilocalories come from the FAO. Product 51 of the table (bread, flour, pasta, sweets, ready meals) has no FAO group of its own. Its hours are spread over the plant groups by kilocalories (main), or all go to cereals (variant), or are spread over all eleven groups (added after the run).

**Three cases.** Each region keeps its own kilocalories above the need; only the hours behind them change.

- **Today's convention:** the food above the need has the mix of all the region's food.
- **Cheapest first:** the food above the need is the region's food with the fewest hours for each kilocalorie, group by group.
- **Costliest first:** the opposite. Printed for reference only.

**Worked example, India.** Supply is 2,612 kilocalories a person a day, so 259 are above the need. For 1,425 million people that is 259 × 365 × 1,425 million = 1.35 × 10^14 kilocalories a year. India's food takes 356 hours for each million kilocalories on average, so today's convention gives 48.0 billion hours. India's cheapest groups are sugar (66 hours for each million kilocalories), coffee, tea and spices (89), and oils (174). Filled from those, the same kilocalories take 10.9 billion hours, 81 for each million kilocalories.

Billion hours a year, no reserve:

| Region | Supply, kcal a day | Share above the need | Today's convention | Cheapest first, main | Cheapest first, 51 to cereals | Cheapest first, roots-to-fruit by tonnes | Cheapest first, 51 over all groups (not declared) | Costliest first |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| World | 3,014 | 18.2% | 323.2 | 99.1 | 57.6 | 96.5 | 86.9 | 958.2 |
| United States | 3,930 | 40.1% | 14.9 | 6.8 | 1.8 | 6.6 | 5.0 | 26.7 |
| European Union (27) | 3,555 | 33.7% | 25.7 | 11.7 | 5.0 | 11.7 | 9.8 | 48.2 |
| China | 3,473 | 32.3% | 107.8 | 41.0 | 37.1 | 40.1 | 37.0 | 235.9 |
| India | 2,612 | 9.9% | 48.0 | 10.9 | 5.8 | 10.3 | 10.6 | 173.7 |
| Africa outside South Africa | 2,558 | 8.0% | 26.6 | 0.6 | 0.5 | 0.6 | 0.6 | 121.5 |
| Brazil | 3,394 | 30.7% | 7.0 | 3.2 | 0.1 | 3.0 | 2.4 | 12.9 |

For one person (7.90 billion people): today's convention 40.9 hours a year; cheapest first 7.3 to 12.5. Beside the report's 110 billion hours of missing teachers and health workers: today's 323 billion is 2.9 times as much; cheapest first, 58 to 99 billion, is 0.5 to 0.9 times as much.

**Why the cheapest-first figure is probably too low.**

- **Some foods reach people inside other products.** Where the food is bought, a group has only the hours of the products bought as that group. In China, raw milk took 2.6 billion hours, and only 0.4 billion reach buyers as milk or dairy; the rest reaches buyers inside other products (food products nec, restaurants) or abroad. So milk in China shows 14 hours for each million kilocalories, and eggs 7, and cheapest first takes them first. Spreading product 51 over all groups lifts China's milk to 69 and eggs to 62. The world figure moves to 86.9, because the plant groups then get less of product 51.
- **The table's split between crops.** Africa outside South Africa's cereals show 11 hours for each million kilocalories where bought, because of the near-empty cell above. So Africa's cheapest-first figure is 0.6 of 26.6 billion.

### 3. Hunger inside a region

**A reserve for the hungry does not change today's figure.** Example: two people, A gets 3,000 kilocalories a day and B gets 1,800. The average is 2,400, so today's figure is 2,400 − 2,353 = 47 a person, 94 for the two. B lacks 553 to reach the need. A has 647 above it. After A's food lifts B, 647 − 553 = 94 is left: the same 94. The region's average already nets B's shortfall against A's surplus. Subtracting the shortfall again counts it twice. The run checks this with a log-normal spread (defined below) for supplies of 2,400 to 3,930 and spreads of 0.20 to 0.35 (FG10).

**What does change the figure is how food is shared.** Today's figure assumes even sharing inside the region. If food stays shared as it is now, a region must keep some supply above the need so that the people at the bottom get enough. Call that extra supply **R**, in kilocalories a person a day. The share above the need becomes (supply − need − R) ÷ supply, or zero.

**A model for R.** Assume each region's food is spread between its people on a log-normal curve, a common model of how intake varies. Its width is the **coefficient of variation (CV)**: the spread ÷ the average. Assume a person who gets less than 1,800 kilocalories goes hungry (a round figure near the FAO minimum, not read from a file). Then:

- The CV that puts 8.2% of the world below 1,800 at the world's supply of 3,014 is **0.340**. The CV that puts 20% below 1,800 at Africa outside South Africa's 2,558 is 0.357. (The published 20% is for all of Africa, a slightly different region.)
- The supply at which only 2.5% get less than 1,800: CV 0.20, 2,706 (R = 353); CV 0.25, 3,006 (R = 653); CV 0.30, 3,341 (R = 988); CV 0.35, 3,713 (R = 1,360).

Share of food hours above the need, today's mix, by reserve R:

| Region | Supply | Below 1,800 at CV 0.30 (model) | R = 0 | R = 200 | R = 400 | R = 600 | R = 800 | R = 1,000 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| World | 3,014 | 5.4% | 18.2% | 11.2% | 7.2% | 4.9% | 3.1% | 1.4% |
| United States | 3,930 | 0.6% | 40.1% | 35.0% | 29.9% | 24.9% | 19.8% | 14.7% |
| European Union (27) | 3,555 | 1.5% | 33.7% | 28.0% | 22.4% | 16.8% | 11.2% | 5.7% |
| China | 3,473 | 1.8% | 32.3% | 26.5% | 20.7% | 15.0% | 9.2% | 3.5% |
| India | 2,612 | 13.1% | 9.9% | 2.3% | 0 | 0 | 0 | 0 |
| Africa outside South Africa | 2,558 | 14.7% | 8.0% | 0.2% | 0 | 0 | 0 | 0 |
| Brazil | 3,394 | 2.2% | 30.7% | 24.8% | 18.9% | 13.0% | 7.1% | 1.2% |

World hours above the need, billion a year:

| R | Today's convention | Cheapest first, main | Cheapest first, 51 to cereals | Cheapest first, 51 over all groups (not declared) |
|--:|--:|--:|--:|--:|
| 0 | 323.2 | 99.1 | 57.6 | 86.9 |
| 200 | 199.5 | 69.3 | 32.4 | 61.1 |
| 400 | 128.9 | 47.6 | 14.5 | 43.6 |
| 600 | 87.0 | 31.3 | 4.2 | 30.1 |
| 800 | 55.3 | 17.5 | 2.4 | 19.1 |
| 1,000 | 24.5 | 5.3 | 1.0 | 8.5 |

**In plain words.** With food shared evenly inside each region, 323 billion hours are above the need, or 58 to 99 billion if the food above the need is the cheapest. With food shared as it is now, and a spread like the one that matches today's hunger (CV about 0.34), each region needs about 1,000 to 1,300 kilocalories a person a day above the need before almost nobody gets less than 1,800 (CV 0.30 gives 988; CV 0.34 gives about 1,280). At R = 1,000 the world has 24.5 billion hours above the need, or 5.3 billion cheapest first. India and Africa outside South Africa have none from R = 400 on.

### 4. 400 g of fruit and vegetables a day

**The figure.** 400 g a person a day (WHO) is 146 kg a year. Fruit and vegetables are the FAO's vegetables (2601 to 2605) and fruit (2611 to 2625), without potatoes and other starchy roots. Plantains are in the FAO's fruit. Hours for each kilogram are the region's roots-to-fruit hours where grown, split by T or K as above; under K, the region's present mix of vegetables and fruit at the shop is used. "Now" is the FAO's fruit and vegetables at the shop, in grams a person a day.

| Region | Grams a day at the shop now | Hours a kg, T | Hours a kg, K | 400 g a day, T | 400 g a day, K | Now, T | Now, K |
|---|--:|--:|--:|--:|--:|--:|--:|
| World | 646 | 0.216 | 0.114 | 31.5 | 16.6 | 51.0 | 26.9 |
| United States, as in the table | 847 | 0.015 | 0.009 | 2.2 | 1.3 | 4.7 | 2.7 |
| United States, farm hours × 3.6 | 847 | 0.026 | 0.015 | 3.8 | 2.2 | 8.0 | 4.6 |
| European Union (27) | 666 | 0.046 | 0.028 | 6.8 | 4.1 | 11.3 | 6.8 |
| China | 1,422 | 0.139 | 0.102 | 20.3 | 14.9 | 72.1 | 52.8 |
| India | 435 | 0.413 | 0.197 | 60.4 | 28.8 | 65.7 | 31.3 |
| Africa outside South Africa | 360 | 0.435 | 0.190 | 63.5 | 27.7 | 57.1 | 24.9 |
| Brazil | 427 | 0.027 | 0.014 | 4.0 | 2.0 | 4.3 | 2.2 |

The last four columns are hours a person a year. Example: Africa outside South Africa has 360 g at the shop, 40 g short of 400. 40 g a day is 14.6 kg a year. At 0.190 to 0.435 hours a kg that is 2.8 to 6.4 hours a person a year, or 3.4 to 7.7 billion hours for its 1,217 million people.

### What this does not show

1. **How the hours split inside the roots-to-fruit product.** K and T are conventions. The truth can lie outside both: pulses, for example, can take more hours a tonne than vegetables.
2. **Whether the table's split of a region's farm hours between crop products is right.** It is not right for China's wheat or Africa's other cereals, and so the cheapest-first figures for China and Africa are too low. The euro split is a second convention, not a repair.
3. **Food that reaches people inside other products, and restaurants.** Eggs, milk and sugar show too few hours where bought. Hotels and restaurants (73.6 billion hours above the need by today's shares) are outside every case here.
4. **Work that the labour statistics miss**: unpaid family farm work, and farm workers without papers. The US repair (× 3.6) is rough. With it, US roots-to-fruit takes 42.8 hours for each million kilocalories instead of 25.3.
5. **How food is really spread inside a region.** No measured spread, regional hunger figure or depth of the food deficit is on this computer. The log-normal spread and the 1,800 minimum are assumptions; the need of 2,353 is an average for all ages.
6. **Nutrients beyond energy and 400 g of fruit and vegetables**: protein, vitamins, freshness, variety. Food thrown away after the shop, and peel and stones in the shop weight, are inside "now".

```
python -I food_groups.py           # all four parts and the declared outcomes; writes food_groups_result.json
python -I food_groups.py --test    # self-tests S0 to S9
```

## Fruit and vegetable supply (2026-12-22, later)

**The question.** The research review `02-research/Report_essentials-counting-review.md` (section 1) quotes fruit and vegetable figures that an earlier helper worked out in scripts that were not kept. Do the same figures come back from a script in this folder that anyone can run?

**Terms used in this section.**

- **At the shop** is the FAO's *food supply*: food that reaches shops and kitchens, before what people throw away at home. FAO element 645, kilograms a person a year, × 1,000 ÷ 365 gives grams a day.
- **Vegetables** is FAO item group 2918: tomatoes and products (2601), onions (2602), other vegetables (2605). Potatoes and pulses are not in it.
- **Fruit** is FAO item group 2919, "Fruits - Excluding Wine": items 2611 to 2625. Plantains are in it.
- **Production ÷ domestic supply** is tonnes grown in the area ÷ tonnes used in the area (FAO elements 5511 and 5301). Below 1, the area brings in more than it sends out.

Script `fruit_veg_supply.py`; transcript `FRUIT_VEG_RUN.txt`. It reads the 2022 rows straight from the FAO bulk file. The run takes about 10 seconds. Its seven self-tests (T1 to T7) pass. T7 shows that all 21,065 rows it reads equal the same rows of `fbs_2022.csv`, the cut copy the other scripts read.

### Declared outcomes

Declared in `DECLARED.md` before the run. FV1 to FV3 are *weak*: the FAO group rows were printed once while the item codes were looked up.

| Id | Check | Result |
|---|---|---|
| FV1 (size, *weak*) | World fruit and vegetables at the shop, 600 to 700 g a day | **HELD.** 643.0 g |
| FV2 (*weak*) | Africa, Eastern Africa and Southern Asia each below 400 g; Eastern Africa the lowest | **HELD.** 369, 282 and 385 g |
| FV3 (*weak*) | All 22 of the earlier helper's figures come back | **HELD.** 22 of 22 |
| FV4 | Brazil's "Oranges, Mandarines" exports above 3 million tonnes | **HELD.** 10.6 million tonnes, of 18.0 grown |
| FV5 | No item of the food balance sheets is a juice | **HELD.** None of 124 item names contains "juice" |
| FV6 (size) | US oranges and apples together, 25% to 60% of fruit by weight | **HELD.** 52.9% |
| FV7 | Grown + brought in − sent abroad − stock added = used, within 1% | **HELD.** Largest gap 0.01% |

**Difference from the earlier helper.** None: every figure comes back. `food_groups.py` printed 646 g for the world, not 643. It adds up countries: 1,864 million tonnes for 7.90 billion people. The FAO's world row is 1,876 million tonnes for 7.99 billion people. The gap is the countries that have no row of their own.

### 1. Fruit and vegetables at the shop, grams a person a day

| Area | Vegetables | Fruit | Sum |
|---|--:|--:|--:|
| World | 406 | 237 | 643 |
| Africa | 185 | 184 | 369 |
| Eastern Africa | 112 | 170 | 282 |
| Southern Asia | 227 | 158 | 385 |
| European Union (27) | 376 | 290 | 666 |
| United States | 350 | 497 | 847 |
| Germany | 502 | 253 | 755 |
| China (with Hong Kong, Macao and Taiwan) | 1,099 | 306 | 1,404 |
| China, mainland | 1,115 | 307 | 1,422 |
| India | 262 | 174 | 435 |

Example, world: vegetables 148.33 kg a person a year × 1,000 ÷ 365 = 406.4 g a day; fruit 86.37 kg = 236.6 g; together 643.0 g. The same figure comes from food tonnes ÷ people ÷ 365 (self-test T2).

### 2. The European Union (27) against the United States, a person a day

| | EU-27 | US | US ÷ EU |
|---|--:|--:|--:|
| Vegetables, g | 376 | 350 | 0.93 |
| Fruit, g | 290 | 497 | 1.71 |
| Sugar and sweeteners, kcal | 397 | 594 | 1.50 |
| Vegetable oils, kcal | 517 | 763 | 1.47 |
| All food, kcal | 3,555 | 3,930 | 1.11 |

### 3. Production ÷ domestic supply, tonnes

| Area | Vegetables | Fruit | Oil crops |
|---|--:|--:|--:|
| European Union (27) | 0.85 | 0.80 | 0.63 |
| United States | 0.68 | 0.29 | 1.69 |
| Germany | 0.21 | 0.29 | 0.34 |
| World (a check: trade nets out) | 0.98 | 0.97 | 1.00 |

Example, Germany's vegetables: 3.4 million tonnes grown, 15.9 brought in, 2.7 sent abroad, 0.2 added to stock, 16.4 used. 3.4 ÷ 16.4 = 0.21. Most of what Germany brings in is "other vegetables" (11.3 million tonnes) and "tomatoes and products" (4.4 million tonnes, against 0.1 grown).

### 4. Juice in the US fruit figure

**Yes, the US fruit figure includes juice.** The food balance sheets have no juice item. Juice, tins and dried fruit are folded back into the fresh item, at the weight of the fresh fruit they were made from. Brazil shows this: its "Oranges, Mandarines" exports are 10.6 million tonnes, 59% of the 18.0 it grows. Brazil sells most of its oranges abroad as juice.

US fruit by item, grams a person a day (EU-27 in brackets): apples and products 162 (49); oranges and mandarins 101 (73); other fruit 80 (73); pineapples and products 52 (20); lemons, limes and products 47 (10); bananas 30 (28); grapes and products 20 (30); the rest 7 (7). Apples and oranges are 52.9% of US fruit by weight. The sheets cannot say how much of that is juice.

**In plain words.** The earlier figures are right as the FAO prints them. The EU grows about four-fifths of the vegetables and fruit it uses; Germany grows a fifth of its vegetables and three-tenths of its fruit. The US has fewer grams of vegetables than the EU and more of fruit, but a third of its fruit weight is "apples and products", which holds apple juice at fresh weight.

### What this does not show

1. **What people eat.** Food at the shop includes what is thrown away at home, and peel, stones and cores.
2. **How much is fresh.** Juice, paste, tins and dried fruit count at the weight of the fresh produce they came from. An area that buys much processed food shows more grams than it eats as fresh fruit and vegetables. US apples and products is 162 g a day against 49 g in the EU; the run cannot split it into fresh fruit and juice. That needs the FAO's supply and use accounts, which are not on this computer.
3. **Where imports come from, or in which season.** A ratio below 1 says only that the area uses more than it grows. Germany's ratio also counts goods that pass through: it sends 2.7 million tonnes of vegetables abroad.
4. **Oil crops as food.** Oil crops are tonnes of seed, and much of the seed becomes animal feed and oil. The ratio says nothing about the oil people eat.
5. **Hours.** These are tonnes and kilocalories. No hours are counted here.
6. **Who gets the food inside an area.** Each figure is an average over all the area's people. Most rows carry the FAO flag E (estimated).

```
python -I fruit_veg_supply.py           # four parts and the declared outcomes FV1 to FV7
python -I fruit_veg_supply.py --test    # self-tests T1 to T7
```
