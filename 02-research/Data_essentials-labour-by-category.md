# Data: the work behind essentials, category by category

**Version:** 0.8
**Which hours:** this note gives the hours table as it is (7,625 billion hours in the world). The report uses the hours with paid leave taken out (7,344 billion). No category's share differs by more than 0.2 percentage points between the two.
**Type:** dataset note
**Retrieved:** 2026-12-18
**Read:** Opened and read whole: [Cassidy and others 2013](https://iopscience.iop.org/article/10.1088/1748-9326/8/3/034015) (the article page), the [FAO food balance sheets release for 2022](https://www.fao.org/statistics/highlights-archive/highlights-detail/food-balance-sheets-2010-2022-global-regional-and-country-trends/en), the [FAO statement on jobs in food systems](https://www.fao.org/newsroom/detail/almost-half-the-world-s-population-lives-in-households-linked-to-agrifood-systems/en). Opened as a data table: [Our World in Data, minimum daily requirement of calories](https://ourworldindata.org/grapher/minimum-requirement-calories) (FAO figures by country; it has no row for the world). **Not opened:** [Berners-Lee and others 2018](https://eprints.lancs.ac.uk/id/eprint/126752) (the journal site refused; only the abstract was read), the FAO report on farm employment in 2022.
**Local copy:** `06-simulation/data/fao/FoodBalanceSheets_E_All_Data_Normalized.zip` (the FAO food balance sheets, bulk file dated 2026-11-23, 65 MB, this computer only). The hours come from the EXIOBASE table already on this computer, `06-simulation/data/exiobase/IOT_2022_pxp.zip`.

## Why this matters to Aequitas

The author ruled on 2026-12-18 that "waste" is the wrong word for this work. The question is how much work the essentials of life need, one category at a time. **The purpose, in the author's words (2026-12-18):** "to show how much is produced so we may know how much is wasted." Some of what is produced goes to pets or to livestock, and a lot is wasted. So every producer is counted, and a row with a doubtful figure is repaired and marked. It is not left out.

For each category the note sets three things side by side, in physical units and in hours:

1. what people need,
2. what is made,
3. what is lost or not used.

The categories the author named: food, housing, clothing, water (drinking, sanitation, farm use, industry use), medical care, education, sanitation, transport, and the energy, manufacturing and resource extraction that all of these use.

**Status of this version.** The hours are counted for every category. The physical side is done for food only. For food crops, the hours for each kilocalorie are counted region by region.

## The hours, all categories (measured)

**Source.** [EXIOBASE 3](https://www.exiobase.eu/), the table for 2022. It has 200 products and 49 regions. Its makers take the hours from labour statistics and fill gaps with estimates. The run is [`06-simulation/essentials-by-category/`](../06-simulation/essentials-by-category/RESULTS.md).

**Two readings.**

- **Worked:** the hours people worked in the industries of the category. Example: 1,491 billion hours were worked on farms that grow food.
- **Bought:** the hours behind the category's products when a final buyer gets them. It includes every supplier back along the chain, and a share of shop and wholesale hours. Example: the food that people bought had 1,831 billion hours behind it. That is more than the farm hours, because it has the fertiliser, the lorry, the factory and the shop in it. It is less than farms + fishing + factories + all their suppliers would suggest, because some farm products go to other uses, such as cotton for cloth and maize for fuel.

**World total:** 7,625 billion hours in 2022. At 8.0 billion people that is 953 hours a person a year. This total counts paid work and self-employed work in the statistics. It leaves out housework and unpaid care.

| Category | Worked, billion hours | Bought, billion hours | Bought, % of world hours | Bought, hours a person a year |
|---|--:|--:|--:|--:|
| **Food:** farms, fishing, food factories | 1,910 | 1,831 | 24.0 | 229 |
| Food: hotels and restaurants | 334 | 313 | 4.1 | 39 |
| **Clothing:** fibres, textiles, apparel, leather | 278 | 313 | 4.1 | 39 |
| **Buildings:** construction of every kind | 692 | 1,177 | 15.4 | 147 |
| Buildings: real estate services | 38 | 130 | 1.7 | 16 |
| **Water:** collected, purified, distributed | 0.7 | 2.0 | 0.03 | 0.2 |
| **Sanitation:** waste and sewage treatment | 13 | 7 | 0.1 | 0.9 |
| **Health** and social work | 279 | 401 | 5.3 | 50 |
| **Education** | 347 | 408 | 5.4 | 51 |
| **Transport:** services (rail, road, sea, air) | 471 | 334 | 4.4 | 42 |
| Transport: vehicles made | 140 | 315 | 4.1 | 39 |
| Transport: vehicle sale, repair, fuel retail | 406 | 318 | 4.2 | 40 |
| **Energy:** coal, oil and gas extraction | 53 | 37 | 0.5 | 4.6 |
| Energy: refining and fuels | 26 | 74 | 1.0 | 9.3 |
| Energy: electricity, gas, heat | 71 | 51 | 0.7 | 6.4 |
| **Mining:** ores, stone, minerals | 3.4 | 3.8 | 0.05 | 0.5 |
| **Materials:** paper, chemicals, plastics, glass, cement, metals, wood | 436 | 282 | 3.7 | 35 |
| Machines, electronics, furniture, other goods | 209 | 377 | 4.9 | 47 |
| Public administration and defence | 279 | 517 | 6.8 | 65 |
| Everything else (trade, finance, business services, telecoms, recreation, tobacco, print) | 1,640 | 735 | 9.6 | 92 |
| **World** | 7,625 | 7,625 | 100 | 953 |

**How to read the two columns for energy and materials.** Most energy and most materials are bought by other industries and not by final buyers. Their hours are inside the "bought" figure of the category that uses them. Example: the hours in the diesel for a tractor are inside "food". So the "worked" column is the right size for energy (150 billion hours, 2.0% of world hours) and for mining and materials (440 billion hours, 5.8%).

**Three things the table shows.**

- **Food is the largest category.** With restaurants it has 28% of the world's hours behind it.
- **Energy, mining and water are small in hours.** Together their industries have about 2% of the world's hours. They are large in material and pollution, which is a different count.
- **Where the farm hours are.** India has 30.5% of the world's farm and fishing hours. The table's "rest of Africa" region (Africa without South Africa) has 22.7%, China 18.6%, and its "rest of Asia and the Pacific" region 14.9%. Those four regions have 87%.

**Doubts about the hours.**

- **The world total is higher than the figure the project used before.** Earlier runs used about 6.5 trillion hours. The table gives 7.6 trillion. The check declared before the run (5.5 to 7.5 trillion) failed by 0.1 trillion. The source of the 6.5 figure is not written in the older files. One cross-check agrees with the table: the FAO counts 857 million people in primary farm production (2019), and the table has 1,859 billion hours in farms, fibres, fishing and forestry. That is 2,170 hours a worker a year, or about 42 hours a week.
- **Fishing looks too high.** The table has 277 billion fishing hours, which is 19% as many as all food farm hours. The FAO counts 61.8 million people in fishing and the table has 130.1 million, so the row is at least 2 times too high. The extra hours are probably farm work.
- **Water looks too low.** 0.7 billion hours for all the world's water supply is about 350,000 full-time workers. Much water work is probably filed under construction, public administration, or unpaid carrying of water by households. Not checked.
- **Construction is one row.** The table does not separate homes from offices, roads and factories.

## Food

### Kilocalories (measured, with one figure from a secondary source)

All figures are kilocalories a person a day unless the row says otherwise.

| What | Figure | Year | Source | Opened? |
|---|--:|---|---|---|
| **Supply.** Food that reaches shops and homes | 2,985 | 2022 | [FAO, food balance sheets 2010 to 2022](https://www.fao.org/statistics/highlights-archive/highlights-detail/food-balance-sheets-2010-2022-global-regional-and-country-trends/en) | Yes |
| **Minimum need.** The least energy for a healthy low weight at low activity. Pakistan 1,741, Nigeria 1,744, Indonesia 1,799, India 1,810, China 1,905, United States 1,972 | 1,741 to 1,972 | 2025 | [FAO figures, shown by Our World in Data](https://ourworldindata.org/grapher/minimum-requirement-calories) | Yes. No world row is given |
| **Average need.** The energy for a normal active life, averaged over ages and sexes | 2,353 | about 2013 | [Berners-Lee and others 2018](https://eprints.lancs.ac.uk/id/eprint/126752), as reported by [Anthropocene Magazine](https://www.anthropocenemagazine.org/2018/07/we-can-feed-the-world-if-we-reclaim-our-crops-from-livestock/) | No. A news report of the paper |
| **Lost between harvest and the shop door** | 13.3% of food produced | 2023 | [FAO, indicator 12.3.1](https://www.fao.org/sustainable-development-goals-data-portal/data/indicators/1231-global-food-losses/en) | Yes (read for [the food waste note](Data_waste-food.md)) |
| **Wasted in shops, restaurants and homes.** By weight, inedible parts included | 19% of food that reaches consumers | 2022 | [UNEP, Food Waste Index Report 2024](https://www.unep.org/resources/publication/food-waste-index-report-2024) (link not verified) | No |
| **Crops grown**, 41 major crops, in plant form | 9.46 × 10^15 kilocalories a year | about 2000 | [Cassidy and others 2013](https://iopscience.iop.org/article/10.1088/1748-9326/8/3/034015) | Yes |
| Of the crops grown: eaten directly by people | 55% | about 2000 | the same paper | Yes |
| Of the crops grown: fed to animals | 36% | about 2000 | the same paper | Yes |
| Of the crops grown: fuel and industry | 9% | about 2000 | the same paper | Yes |
| Of the feed kilocalories: come back as meat, milk and eggs | 11% (89% is lost) | about 2000 | the same paper | Yes |
| **Crops that arrive as food**, plants and animal products together | 59% of crops grown (5.57 × 10^15) | about 2000 | the same paper | Yes |

**The sum, at the shop door.** 2,985 kilocalories reach each person. The average need is 2,353. So the supply is 2,985 ÷ 2,353 = 1.27 times the average need, and 1.5 to 1.7 times the minimum need. This sum uses the 2,353 figure, which was not read in the paper itself.

**The sum, at the farm gate.** 13.3% is lost before the shop. So the food produced for people is 2,985 ÷ 0.867 = 3,443 kilocalories a person a day. The average need is 2,353 ÷ 3,443 = 68% of that.

**The sum, in the field.** Of every 100 kilocalories of crops grown, 59 arrive as food. 36 go to animals and 4 of those come back. 9 go to fuel and industry. The paper says the crops grown could feed about 4 billion more people if people ate them directly. The data are from about the year 2000. The paper leaves out grass-fed animals and fish, and it is counted before waste.

### Hours (measured)

| What | Billion hours a year | % of world hours | Hours a person a year |
|---|--:|--:|--:|
| Worked on food farms | 1,491 | 19.6 | 186 |
| Worked in fishing | 277 | 3.6 | 35 |
| Worked in food factories | 142 | 1.9 | 18 |
| **Behind all food bought**, with suppliers and shops | **1,831** | **24.0** | **229** |
| Behind hotel and restaurant services | 313 | 4.1 | 39 |

### Hours above the need, if hours go with kilocalories (not measured: one assumption)

No source measures the hours for the food that people need. To get a figure, one assumption is necessary: **the hours go with the kilocalories.** If 21% of the kilocalories are above the need, 21% of the hours are too.

| Count from | Share above the average need | Hours above the need, billion | Hours a person a year |
|---|--:|--:|--:|
| The shop door: 1 − 2,353 ÷ 2,985 | 21% | 388 | 49 |
| The farm gate: 1 − 2,353 ÷ 3,443 | 32% | 580 | 72 |

**Why this assumption is weak.** Three measured facts work against it.

1. **The hours are not where the surplus is.** 87% of farm and fishing hours are in India, Africa, China and the rest of Asia. The countries with the highest supply a person are in Europe and the Americas, where farms use few hours.
2. **A kilocalorie of meat has more hours in it than a kilocalorie of grain.** The animal eats 9 kilocalories of feed for each 1 it gives back, on average.
3. **Food thrown away at home has all the hours in it.** Food lost in the field has only the growing hours.

So the 388 and 580 figures show the size of the question. They are not a result.

### Hours for each kilocalorie of crops, region by region (measured)

**What is divided by what.** The hours are the hours worked in crop farming in a region, with the hours of every supplier: the people who made the tractor, the fuel and the fertiliser. The kilocalories are the energy in the food crops grown in that region. Both are for 2022. The run is [`06-simulation/essentials-by-category/`](../06-simulation/essentials-by-category/RESULTS.md).

**Sources.** Hours and crop tonnes: EXIOBASE 3. Its crop tonnes are in ten classes (rice, wheat, other cereals, roots and tubers, pulses, nuts, vegetables, fruits, oil crops, sugar crops). Energy in each crop: [FAO, Food Balance Sheets handbook, annex I](https://www.fao.org/4/x9892e/X9892e05.htm), opened and read.

**The band.** The table says "oil crops" and not "soybeans". So each class has three energy values from the FAO annex: its lowest raw crop, its highest, and the FAO's own generic row for the class. The generic row gives the middle figure. Example: oil crops are 158 kilocalories in 100 g (oil palm fruit), 387 (generic), or 579 (karite nuts).

**One person's need for a year** is 2,353 × 365 = 0.859 million kilocalories.

| Region | Crop hours with suppliers, billion | Share of the world's crop kilocalories | Hours for each million kilocalories (band) | Hours to grow one person's need for a year |
|---|--:|--:|--:|--:|
| Rest of Africa | 278 | 7.6% | 217 (163 to 280) | 187 |
| India | 352 | 10.1% | 207 (156 to 235) | 178 |
| Rest of Middle East | 20 | 1.4% | 86 (59 to 101) | 74 |
| China | 203 | 16.2% | 74 (52 to 87) | 64 |
| Rest of Asia and Pacific | 95 | 10.9% | 52 (39 to 67) | 44 |
| Indonesia | 57 | 8.1% | 42 (29 to 82) | 36 |
| Rest of America | 25 | 5.4% | 28 (20 to 39) | 24 |
| Russia | 5.8 | 3.0% | 11 (9.5 to 13) | 9.7 |
| France | 2.0 | 1.7% | 7.3 (6.1 to 8.0) | 6.2 |
| Germany | 1.3 | 1.1% | 7.1 (5.9 to 7.9) | 6.1 |
| Brazil | 7.1 | 7.1% | 6.0 (3.9 to 8.6) | 5.1 |
| Australia | 0.9 | 1.3% | 4.1 (3.5 to 4.5) | 3.5 |
| United States (farm hours repaired, see below) | 5.5 | 12.7% | 2.6 (2.1 to 3.2) | 2.2 |
| Canada | 1.0 | 1.6% | 3.7 (3.0 to 4.6) | 3.1 |
| **World** | **1,098** | 100% | **65 (48 to 83)** | **56** |

**How to read one row.** France: growing a million kilocalories of crops took 7.3 hours of work, tractor makers included. One person needs 0.859 million kilocalories a year. 0.859 × 7.3 = 6.2 hours of work a year grows that person's food energy.

**What the table shows.**

- **The crops grown hold 2.45 times the energy that 8 billion people need** (band 1.9 to 3.3). Grown: 1.68 × 10^16 kilocalories. Needed: 6.87 × 10^15.
- **The hours depend on the method far more than on the amount.** The same energy takes 3 hours in Canada and 187 hours in the rest of Africa. That is a factor of 60.
- **India and the rest of Africa have 59% of the world's crop farm hours and grow 18% of the kilocalories.**
- **At the world's average method, the needed energy takes 448 billion hours a year.** The world worked 1,098 billion.
- **Suppliers matter where machines do the work.** In France the hours double when suppliers are counted (ratio 2.0). In Canada they are 3.9 times the farm hours. In India the ratio is 1.2.

**What this count leaves out.**

- **Animals and fish.** People worked 463 billion hours with farm animals and 277 billion in fishing. The table has no kilocalories for meat, milk, eggs or fish.
- **Everything after the farm gate:** mills, factories, lorries, shops, kitchens. All food bought has 1,831 billion hours behind it.
- **The mix of crops.** Vegetables, fruit, nuts, roots and pulses take 67% of the crop farm hours and hold 11% of the kilocalories. A healthy diet needs them. A region that grows grain has a lower figure than a region that grows vegetables, for that reason alone.
- **Energy is the only need counted.** Protein and vitamins are not.

**Rows that are repaired or not used.**

- **United States.** Its kilocalories are in every total above: the United States grows 12.7% of the world's crop kilocalories, second after China (16.2%). Its hours in the table above are a repaired figure, because the source table has too few farm hours for it. Two things are true at once.
  - **The table is wrong for US farms.** It gives them 0.33% of US work hours. The US Department of Agriculture counts 2.6 million jobs on farms in 2022, which is 1.2% of US jobs ([USDA Economic Research Service](https://ers.usda.gov/data-products/chart-gallery/chart-detail?chartId=58282); read in a search summary only, the site did not answer). So the table has about a quarter of the real farm work. The missing workers are probably in the table's US forestry row, which has 1.88 million people against 0.52 million in farming. Farming, fishing and forestry together have 2.71 million, the same as the national count (`agriculture_rows.py`). For the other rich countries the table's farm share is as expected: Canada 1.1%, United Kingdom 1.1%, Germany 1.3%, Australia 2.2%, France 2.7%.
  - **US farms do use few hours.** Most of the hours behind US crops are supplier hours, and the table has those: 3.76 billion. A rough repair: multiply the farm hours by 1.2 ÷ 0.33 = 3.6. Then 0.49 × 3.6 + 3.76 = 5.5 billion hours for 2.13 × 10^15 kilocalories. That is 2.6 hours for each million kilocalories, or 2.2 hours to grow one person's need for a year. Canada is 3.1 and Australia 3.5. The repair treats a share of jobs as a share of hours, so it is a rough figure and not a measurement.
- **One crop inside one region.** The table splits a region's farm hours between crops in a way that gives odd results (cereals in Indonesia: 131 hours; cereals in the rest of Africa: 12). Only the sum over all food crops is used for a region.

### Where the food goes, 2022 (measured)

**Source.** [FAOSTAT, Food Balances](https://www.fao.org/faostat/en/#data/FBS). The FAO compiles them from country figures for 189 countries. For each food item they give the tonnes produced, traded, eaten by people, fed to animals, sown, lost before the shop, and used for things that are not food. The run is `food_balance.py` in [`06-simulation/essentials-by-category/`](../06-simulation/essentials-by-category/RESULTS.md).

**How tonnes become kilocalories.** Food for people: the FAO's own kilocalorie figure. Everything else: tonnes times the energy of the raw crop, from the [FAO handbook, annex I](https://www.fao.org/4/x9892e/X9892e05.htm). Example: a tonne of maize holds 3.56 million kilocalories.

**The world.** Kilocalories for each person each day, 7.99 billion people.

| Line | Kilocalories | Share of the crops produced |
|---|--:|--:|
| **Crops produced** | **5,434** | 100% |
| Eaten by people as plant food (reaches the shop) | 2,468 | 45% |
| Fed to animals | 1,494 | 27% |
| Fuel and industry (uses that are not food) | 726 | 13% |
| By-products of mills and presses (bran, oilseed cake). Most of it is animal feed | 406 | 7% |
| Lost between the field and the shop | 268 | 5% |
| Seed | 127 | 2% |
| Stocks and trade that does not add up | −55 | −1% |
| **Animal products produced** (meat, milk, eggs, fish) | **652** | |
| Animal products that reach the shop as food | 529 | |
| **Food that reaches the shop, plants and animals** | **3,003** | |
| Average need | 2,353 | |
| **Reaches the shop and is above the need** | **650** | |

**In plain words.** The world's fields grow 5,434 kilocalories for each person each day. The need is 2,353. So the crops hold 2.3 times the need. Less than half of the crop energy goes to people as food. Animals get about a third (feed plus most of the by-products) and give back 652. Fuel and industry take 13%. 5% is lost before the shop. Of the 3,003 that reach a shop, 650 are above the need: thrown away in shops, restaurants and homes, or eaten beyond the need. The FAO file cannot split those two.

**The United States.** Kilocalories for each US person each day, 341.5 million people.

| Line | Kilocalories | Share of the crops produced |
|---|--:|--:|
| **Crops produced** | **15,560** | 100% |
| Fed to animals | 4,312 | 28% |
| Fuel and industry | 3,352 | 22% |
| Exported, net of imports | 2,842 | 18% |
| Eaten by people as plant food (reaches the shop) | 2,827 | 18% |
| By-products of mills and presses. Most of it is animal feed | 1,752 | 11% |
| Lost between the field and the shop | 604 | 4% |
| Seed | 175 | 1% |
| Taken from stocks | −291 | −2% |
| **Animal products produced** | **1,650** | |
| Animal products that reach the shop as food | 1,101 | |
| **Food that reaches the shop, plants and animals** | **3,930** | |
| Average need (the world figure) | 2,353 | |
| **Reaches the shop and is above the need** | **1,577** | |

**In plain words.** US fields grow 6.6 times the energy that US people need. People get 18% of it as plant food. Animals get about 39% and give back 1,650. Fuel and industry take 22%. 18% is exported. 40% of the food that reaches a US shop is above the need. An older US count agrees with that last line: in 2010, 1,249 of 3,796 kilocalories were thrown away in shops, restaurants and homes, and 2,547 were eaten ([USDA ERS, bulletin EIB-121, table 6](https://ers.usda.gov/sites/default/files/_laserfiche/publications/43833/43680_eib121.pdf?v=24175)).

**Ten places side by side.** The three shares are shares of the plant products used inside the country, after trade.

| Place | Crops produced, kilocalories a person a day | Times the need | Food that reaches the shop | To people as food | To animals as feed | To fuel and industry |
|---|--:|--:|--:|--:|--:|--:|
| World | 5,434 | 2.3 | 3,003 | 45% | 27% | 13% |
| United States | 15,560 | 6.6 | 3,930 | 22% | 33% | 26% |
| Brazil | 15,332 | 6.5 | 3,394 | 30% | 34% | 26% |
| Russia | 12,937 | 5.5 | 3,502 | 30% | 43% | 6% |
| France | 11,099 | 4.7 | 3,543 | 32% | 33% | 17% |
| Indonesia | 6,685 | 2.8 | 2,907 | 60% | 4% | 36% |
| Germany | 6,508 | 2.8 | 3,601 | 30% | 39% | 17% |
| China (mainland) | 5,287 | 2.2 | 3,473 | 42% | 32% | 14% |
| Nigeria | 3,902 | 1.7 | 2,507 | 57% | 14% | 2% |
| India | 3,275 | 1.4 | 2,612 | 70% | 8% | 7% |

**What this count cannot show.**

- **Food thrown away in shops, restaurants and homes,** apart from food eaten beyond the need. The FAO's "losses" stop at the shop door.
- **Pet food.** It is not a line in the file.
- **Grass and crop residues** that animals eat. So "animals give back 652 of about 1,900" is not a full feed count.
- **Palm oil and cane sugar.** The annex gives raw oil palm fruit and raw sugar cane less energy than the oil and sugar made from them. So the by-products line is below zero for Indonesia and Brazil, and their shares are rough.
- **The two counts of crops produced differ a little.** This one gives 2.3 times the need. The count from the EXIOBASE tonnes, above, gives 2.45 (band 1.9 to 3.3). The FAO count is the better one, because it has each crop by name.

### Work hours on each line of the food balance (measured inputs, three conventions)

**What is counted.** The crop hours of each region and crop product, with suppliers, are shared out over the lines of the balance above. The run is `food_hours_by_line.py`. Its four declared checks pass.

**The three conventions.** None of them is a measurement.

1. Inside one region and one crop product, the hours go with the kilocalories. Example: India feeds 8% of its plant products to animals, so about 8% of its crop hours are feed hours. This is done region by region and crop by crop, and not for the world as one lump.
2. A crop that is exported is used the way its importers use that crop.
3. Inside one region, the food above the need has the same mix as all the food at the shop.

**The world's crop hours, 2022.** 1,203 billion hours with suppliers, which is 151 hours for each person. (This figure has coffee, tea and spices in it. The 1,098 above did not.)

| Line | Billion hours | Share of crop hours | Share of crop kilocalories | Hours a person a year |
|---|--:|--:|--:|--:|
| Food for people | 815 | 67.7% | 44% | 103 |
| Animal feed | 134 | 11.1% | 27% | 17 |
| By-products of mills and presses, mostly feed | 72 | 6.0% | 7% | 9 |
| Lost between the field and the shop | 78 | 6.5% | 5% | 10 |
| Fuel and industry | 67 | 5.5% | 14% | 8 |
| Seed | 29 | 2.4% | 2% | 4 |
| Stocks, tourists, residuals | 8 | 0.7% | 0.3% | 1 |

**In plain words.** People get 44% of the crop energy and 68% of the crop hours. Feed and fuel get 41% of the energy and 17% of the hours. The reason is where the work is. Feed and fuel crops are mostly maize, soybeans and sugar cane from farms with machines. Food crops are mostly rice, wheat, vegetables and roots, and most of those hours are in India, Africa and China.

**Animal products.** Beside the feed hours, people worked 463 billion hours with farm animals and 277 billion in fishing (the fishing figure looks too high and is not checked). Together with feed and by-products that is up to 946 billion hours for the 652 kilocalories a person a day that animals give. Plant food took 815 billion hours for 2,468 kilocalories. So a kilocalorie of animal food took about 4 times the farm hours of a kilocalorie of plant food.

**Food that reaches the shop above the need.** This is a different cut. It uses all the hours behind the food that final buyers buy: farm, factory, transport and shop.

| Region | Food at the shop, kilocalories a person a day | Share above the need of 2,353 | Hours behind the food bought, billion | Hours above the need, billion |
|---|--:|--:|--:|--:|
| China | 3,473 | 32% | 326 | 105 |
| India | 2,612 | 10% | 541 | 54 |
| Rest of Asia and Pacific | 2,732 | 14% | 217 | 30 |
| Rest of Africa | 2,558 | 8% | 332 | 27 |
| United States | 3,930 | 40% | 40 | 16 |
| Indonesia | 2,907 | 19% | 78 | 15 |
| Rest of Middle East | 2,884 | 18% | 54 | 10 |
| **World** | 3,003 | 22% | **1,850** | **332 (18%)** |

Hotels and restaurants add 313 billion hours, of which 76 billion are above the need by the same shares.

**How to read it.** The world's food above the need has 332 billion hours behind it, 18% of the food hours. That is 42 hours for each person each year. In kilocalories the share is 22%. The share in hours is lower because India and Africa have the most food hours and the least food above the need.

**Do not add the two tables.** The hours behind food bought already hold the hours of the crops that were lost on the way and of the feed that the animals ate.

**Limits of this count.**

- **"Above the need" is not "thrown away".** It is food thrown away in shops, restaurants and homes plus food eaten beyond the need.
- **A region average hides people who do not get enough.** India's average is 10% above the need, and many people in India are below it.
- **The faults of the hours table are in these figures:** US farm hours are too low, and the split of a region's farm hours between crops is rough.
- **The need of 2,353 is one world figure,** read in a news report only.

### Hours needed: what can now be said

- **Measured:** the hours for each kilocalorie in each region, and the kilocalories grown against the kilocalories needed.
- **Not measured:** one figure for "the hours the world's food needs". It depends on a choice of method. With every region's present method and the present crops, the needed energy takes about 448 billion hours at the farm, against 1,098 billion worked. With the French method everywhere it takes 50 billion.
- **The choice is not free.** The low figures need machines, fuel, fertiliser, land and roads that the high-figure regions do not have now.

### What the next step for food is

1. **Population by region.** With it, the count is each region's own need at its own method, which is a better figure than a world average.
2. **Animal products.** Kilocalories of meat, milk and eggs by region need FAO production figures, which are not on this computer.
3. **A second source for US farm hours,** and for fishing hours.
4. **A count of food thrown away after the shop door,** in kilocalories, to split the 650 above the need. The UNEP Food Waste Index has it by weight.

## The other categories: what to measure

Nothing below is researched yet. The table says what each row needs.

| Category | Physical unit | Need | Made | Lost or unused | Likely source |
|---|---|---|---|---|---|
| Clothing | tonnes of fibre; garments a person | garments a person needs a year | fibre and garments produced | unsold, discarded, worn few times | Textile Exchange, Ellen MacArthur Foundation, UNEP; see [product lifetimes](Data_waste-product-lifetimes.md) and [unsold goods](Data_waste-unsold-goods-and-empty-buildings.md) |
| Housing | dwellings; square metres a person | people without adequate housing | dwellings built a year, dwellings standing | empty dwellings | UN-Habitat, national censuses; see [empty buildings](Data_waste-unsold-goods-and-empty-buildings.md) |
| Water | cubic kilometres a year | litres a person a day for drinking and washing | withdrawals by farms, industry, towns | leaks, irrigation loss | FAO AQUASTAT, WHO and UNICEF Joint Monitoring Programme |
| Sanitation | people served | people without safe toilets and sewage treatment | people served now | untreated wastewater | WHO and UNICEF Joint Monitoring Programme, UN-Water |
| Medical care | workers for each 1,000 people | the WHO staffing threshold | health workers now | see [health care](Data_waste-health-care.md) | WHO Global Health Workforce statistics |
| Education | teachers; years of school | children out of school; teachers missing | teachers now | | UNESCO Institute for Statistics |
| Transport | passenger-kilometres, tonne-kilometres | | distance travelled, vehicles made | empty seats, empty lorry runs, idle cars | International Transport Forum, IEA |
| Energy | exajoules | energy for a decent life a person | primary energy supplied | heat lost in conversion | IEA; decent-living-energy studies |
| Materials and mining | tonnes | | tonnes extracted | scrap, short product lives | UNEP International Resource Panel |

## Limits

- **Hours are paid and self-employed work only.** A family that carries water or cooks is not counted.
- **The need figures are for energy only.** A diet can have enough kilocalories and too little protein, iron or vitamin A.
- **The crop figures are from about the year 2000.** The share that goes to fuel has grown since. The paper says maize and sugar cane for fuel were 4% of crop kilocalories in 2010.
- **The 2,353 figure was not read in its source.**
- **Weight is not energy.** The 13.3% and 19% loss figures are by weight or by value, and the UNEP figure includes peel and bones.
- **The year of the hours (2022) and the years of the food figures differ.**

## Related

- [Report: the essentials of life](Report_essentials-produced-needed-lost.md) · [Data: evidence tables](Data_essentials-evidence-tables.md) · [Data: food waste](Data_waste-food.md) · [Data: waste by sector](Data_sector-waste.md) · [Problem: artificial scarcity](Problem_artificial-scarcity.md) · [Data: published counts of unproductive labour](Data_unproductive-labour-published-estimates.md) · [Data: labour and pollution intensity](Data_labour-and-pollution-intensity.md)
- [debit-tolerance](../01-wiki/debit-tolerance.md)
