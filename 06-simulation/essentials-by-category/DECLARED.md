# Declared before the run: world hours by product

**Date:** 2026-12-18. Written before `world_hours.py` printed any figure.

## What the run does

It reads one table, EXIOBASE 3 for 2022 (200 products, 49 regions). It prints the hours of work in the world, product by product, in two readings.

- **Worked:** the hours that people worked in the industry that makes the product. This is a column of the table. No model is used.
- **Bought:** the hours behind the product when a final buyer gets it. It adds the work in every supplier, back along the chain. It uses the standard input-output sum, `m = e (I − A)^-1`, where `e` is the hours per euro of output and `A` is the table of inputs per euro of output.

The run does not group the products into categories. It writes all 200 rows to `world_hours_result.json`. The grouping is a later step that anybody can check by name.

## Inputs

| Input | Measured or assumed | Source |
|---|---|---|
| Hours worked, by product and region | Measured by the makers of the table from labour statistics. EXIOBASE fills gaps with estimates | `06-simulation/data/exiobase/IOT_2022_pxp.zip`, employment account |
| Inputs per euro of output | The same table | the same file |
| Final demand by product, region and kind of buyer | The same table | the same file |

No share is assumed. No simulated person is used.

## Outcomes declared

| Id | Check | Passes when |
|---|---|---|
| W1 (level) | World hours in the table | between 5.5 and 7.5 trillion hours. Earlier project runs used about 6.5 trillion |
| W2 (identity) | Sum of the bought reading over every product and every kind of buyer | equals the worked total within 0.1% |
| W3 (level) | Share of world hours worked on farms (products 1 to 14) | between 20% and 45%. The International Labour Organization counts about 26% of world jobs in agriculture, and farm hours a job differ from the average |

If W1 or W3 fails, the result is printed with the failure, and no figure is quoted until the cause is found.

## What it cannot show

- Hours a year in a product are not hours a tonne or hours a kilocalorie. Those need physical data from other sources.
- EXIOBASE has one row for all construction. It does not separate homes from other buildings.
- Unpaid work (a family that grows its own food and is not in the labour statistics, housework, care) is outside the table.

---

# Declared before the run: food hours for each kilocalorie, by region

**Date:** 2026-12-18. Written before `food_hours_per_kcal.py` printed any figure. **One thing was seen first:** the world tonnes of each crop class, during a look at which farm product each class belongs to. So no check below is on tonnes.

## What the run does

It divides the hours worked in crop farming by the kilocalories in the crops grown, for each of the 49 regions of the table.

## Inputs

| Input | Measured or assumed | Source |
|---|---|---|
| Hours worked in each crop product, by region | Measured (the table's employment account) | `world_hours_result.json`, from EXIOBASE 3, 2022 |
| Tonnes of crops grown, 10 food classes, by region | Measured (the table's material account, which takes them from FAO production figures) | `IOT_2022_pxp.zip`, `material/F.txt` |
| Kilocalories in 100 g of each crop | Published factors | [FAO, Food Balance Sheets handbook, annex I](https://www.fao.org/4/x9892e/X9892e05.htm) |
| Which crop inside a class | **Not known.** The table has "oil bearing crops" and not "soybeans". | Handled by three values: the lowest raw crop of the class, the highest, and the FAO's own generic row for the class ("not elsewhere specified"), called the middle |
| Average need, 2,353 kilocalories a person a day | Published, read only in a news report | Berners-Lee and others 2018 |
| World population, 8.0 billion | Published | FAO press statement, 2023 |

## Outcomes declared

| Id | Check | Passes when |
|---|---|---|
| K1 (level) | World kilocalories in food crops, middle value | between 9.46 × 10^15 (the figure of Cassidy and others for about 2000) and 2.0 × 10^16. A weak check: the tonnes were seen first |
| K2 (level) | Cereal hours for each million kilocalories, India against the United States | India's figure is at least 20 times the United States' figure. Neither figure was seen before |
| K3 (cover) | Regions that have crop tonnes and no hours, or hours and no tonnes, in one product | Reported as a count. More than 5% of world tonnes in such cells is a failure |

## What it cannot show

- Animal products and fish. Their hours are counted, and their kilocalories are not in the table.
- What a healthy diet needs beside energy.
- The hours after the farm gate.

## Added before the second parse: farm hours with suppliers

**Why.** A farm that uses a tractor has few farm hours. The hours of the people who made the tractor, the fuel and the fertiliser are in other industries. `world_hours.py` now also saves, for each product and region, the hours behind the whole output with every supplier (`m × x`). Written before that figure was seen for any region.

| Id | Check | Passes when |
|---|---|---|
| K4 (level) | France, all food crops: hours with suppliers against farm hours alone | the figure with suppliers is at least 2 times the farm figure |
| K5 (level) | India, the same | the figure with suppliers is less than 1.3 times the farm figure |

**Known limit of this count.** A crop that is an input to another crop product (seed, for example) is counted in both, so the sum over crop products is a little too high.

---

# Declared before the run: the food balance, from field to plate

**Date:** 2026-12-18. Written before `food_balance.py` printed any figure. Seen first: the list of elements, items, units and years in the FAO file. No sum was seen.

## What the run does

It reads the FAO food balance sheets for 2022. For the world and for single countries it counts, in kilocalories, what is produced and where it goes: food for people, animal feed, seed, losses before the shop, uses that are not food (fuel and industry), and exports.

## Inputs

| Input | Measured or assumed | Source |
|---|---|---|
| Tonnes produced, imported, exported, fed, sown, lost, processed, used for non-food, eaten, by item and country | Compiled by the FAO from country figures. The FAO estimates some cells (each has a flag) | [FAOSTAT, Food Balances (2010 onward)](https://www.fao.org/faostat/en/#data/FBS), bulk file dated 2026-11-23, kept at `06-simulation/data/fao/` (not published) |
| Kilocalories of each item as food, by country | The same file | the same |
| Kilocalories in a tonne that is not eaten (feed, seed, loss) | **Derived, one rule:** the same item's food kilocalories ÷ its food tonnes in that country. Where a country eats none of the item, the world figure for the item | the same file |
| Average need, 2,353 kilocalories a person a day | Published, read in a news report only | Berners-Lee and others 2018 |

## Outcomes declared

| Id | Check | Passes when |
|---|---|---|
| B1 (level) | World food supply, kilocalories a person a day, 2022 | between 2,925 and 3,045. The FAO published 2,985 in July 2024; this file is a later release |
| B2 (identity) | World, every item: food + feed + seed + losses + processing + non-food + tourist + residuals | equals domestic supply within 1% of tonnes |
| B3 (identity) | World: the items' food kilocalories, added by this run's groups | equal the FAO's own grand total within 0.5% |
| B4 (level) | World kilocalories in primary crops produced | inside the band of the EXIOBASE count, 1.33 to 2.27 × 10^16 |
| B5 (level) | World: feed as a share of the end uses of plant products | between 20% and 45%. Cassidy and others found 36% of crop energy for about 2000 |
| B6 (level) | United States: kilocalories in primary crops produced, a person a day | between 14,200 and 21,700, the band of the EXIOBASE count |

## What it cannot show

- **Food thrown away in shops, restaurants and homes.** The FAO's "losses" stop at the shop door. Food supply is what reaches the shop.
- **Oilseed cake and other by-products.** When soybeans are pressed, the oil is an item in the file and the cake is not. The cake is animal feed. The run shows it as one line, "by-products of processing", and cannot split it.
- **Pet food** is not a line in the file.
- **Grass.** Animals also eat grass and crop residues, which are not in the file.

---

# Declared before the run: work hours on each line of the food balance

**Date:** 2026-12-18. Written before `food_hours_by_line.py` printed any figure.

## What the run does

It takes the crop hours of each region and each crop product (with suppliers) and shares them out over the lines of the food balance: food for people, animal feed, by-products, fuel and industry, losses before the shop, seed. Then it counts the hours behind the food that reaches the shop above the need, region by region.

## Inputs

| Input | Measured or assumed | Source |
|---|---|---|
| Crop hours with suppliers, 49 regions × 7 crop products | Measured (with the faults named in RESULTS.md: US farm hours too low, the split between crops inside a region rough) | `world_hours_result.json`, EXIOBASE 3, 2022 |
| Where each crop's kilocalories go, by country | Compiled by the FAO | FAO food balance sheets, 2022 |
| Which FAO country is in which region of the table | A list written here from the EXIOBASE region definitions. Egypt is put in the Middle East region | `REGION_OF` in the script; check H2 tests it |
| Hours behind the food that the final buyers of each region buy | Measured | `world_hours_result.json` |

## Three conventions (none of them is a measurement)

1. **Inside one region and one crop product, the hours go with the kilocalories.** If 30% of a region's wheat energy is fed to animals, 30% of its wheat hours are feed hours.
2. **A crop that is exported is used the way its importers use that crop.** The importers of that crop product are taken together, weighted by their net imports.
3. **Inside one region, the food above the need has the same mix as all the food at the shop.**

A crop that is processed (pressed, milled, brewed) is followed into the region's processed products (oils, sugar, alcoholic drinks) and their uses. The energy that does not arrive in a processed product is the by-products line.

## Outcomes declared

| Id | Check | Passes when |
|---|---|---|
| H1 (identity) | The hours on all lines | add to the crop hours of the seven crop products within 0.1% |
| H2 (level) | The six regions with the most crop kilocalories: crop kilocalories from the FAO file | inside the EXIOBASE band for that region, widened by 10% each way. At most one of the six may fail |
| H3 (level) | World: share of crop hours on the line "food for people" | between 50% and 80%. It is expected to be above the 45% share of kilocalories, because vegetables and the farms of poor regions take many hours and feed people |
| H4 (level) | World: hours behind food above the need, as a share of the hours behind all food bought | between 5% and 21.6%. 21.6% is the share in kilocalories (650 of 3,003) |

## What it cannot show

- The hours behind food thrown away, apart from food eaten beyond the need.
- Pet food.
- The hours of unpaid farm families that the labour statistics miss.

---

# Declared before the run: unpaid work by country, and paid hours by the region that buys

**Date:** 2026-12-18. Written before `unpaid_work.py` and `hours_by_buyer.py` printed any figure.

## Unpaid work

**What the run does.** For each of 11 countries it multiplies the hours a day that women and men aged 15 and over spend on unpaid care and domestic work by the number of people aged 15 and over, and sets the result beside the country's paid hours.

| Input | Measured or assumed | Source |
|---|---|---|
| Hours a day of unpaid care and domestic work, women and men aged 15 and over | Measured by national time-use surveys of different years | United Nations Statistics Division and UN Women, read on [Our World in Data](https://ourworldindata.org/grapher/time-spend-in-domestic-work-female-vs-male?tab=table) |
| People aged 15 and over, 2023 | Published | UN World Population Prospects 2024, read on [Our World in Data](https://ourworldindata.org/grapher/population-young-working-elderly?tab=table) |
| Paid hours, 2022 | Measured | `world_hours_result.json`, EXIOBASE 3 |
| Half of the people aged 15 and over are women | **Assumed** | |

| Id | Check | Passes when |
|---|---|---|
| U1 (level) | India: unpaid hours against paid hours | unpaid is between 0.5 and 1.5 times paid |
| U2 (level) | The 10 countries that the hours table has by name, together: unpaid hours a year | between 2,000 and 4,500 billion. The ILO counts 5,986 billion for 64 countries with two thirds of the world's working-age people; these 10 have about half of the world's adults |

## Paid hours by the region that buys

**What the run does.** It takes the hours behind what the final buyers of each region buy (households, government, investment), groups them into the categories of the report, and divides by the region's population.

| Input | Measured or assumed | Source |
|---|---|---|
| Hours behind final purchases, by product and buying region | Measured | `world_hours_result.json`, EXIOBASE 3, 2022 |
| Population by region | Published | FAO food balance sheets, 2022, with the country list of `food_hours_by_line.py` |
| Shop and wholesale hours shared to goods by spending | A convention, the same as in `categories.py` | |

| Id | Check | Passes when |
|---|---|---|
| P1 (identity) | Hours over all buying regions | add to the world total within 0.1% |
| P2 (level) | United States, all categories, hours a person a year | between 1,398 and 2,100. An older project run gave 1,398 for consumption without investment |
| P3 (level) | Clothing hours a person: United States against India | the United States figure is at least 2 times India's |
| P4 (level) | Population of all regions together | within 1% of 7,993 million |

---

# Declared before the run: the hours table with the hours a worker of the national accounts

**Date:** 2026-12-18. Written before `hours_per_worker.py` printed any figure.

**Why.** The hours table (EXIOBASE 3) counts a worker's usual weekly hours for 52 weeks. Paid leave and public holidays are not taken out. Second sources showed this for Germany, Japan and the United States (RESULTS.md, on W1).

**What the run does.**

1. For each of the 44 countries that the table has by name, it reads two figures from the table itself: the people employed and the hours worked. Hours ÷ people is the table's own hours a worker a year.
2. It divides the hours a worker a year of the national accounts (Penn World Table, 2022) by the table's own figure. The result is the country's factor. Example with the figures of the second sources: Germany 1,340 ÷ 1,776 = 0.75.
3. It multiplies the hours of every industry of that country by the factor.
4. It solves the hours behind final purchases again, with every supplier back along the chain, and prints the tables of `hours_by_buyer.py` again.

| Input | Measured or assumed | Source |
|---|---|---|
| Hours worked and people employed, by industry and region, 2022 | Measured | EXIOBASE 3, employment account |
| Hours a worker a year, 44 countries, 2022 | Published, from national accounts | Penn World Table 11.0, read on [Our World in Data](https://ourworldindata.org/grapher/annual-working-hours-per-worker?tab=table&time=2022) on 2026-12-18 |
| The factor is the same for every industry of a country | **Assumed** | |
| The five "rest of" regions keep the table's hours | **Assumed.** No one national-accounts figure exists for a group of countries | |
| Population by region | Published | FAO food balance sheets, 2022 |

**The rule is the same for every named country.** The factor is used when it is below 1 and when it is above 1. A country is not left out because its factor looks wrong; it is reported.

| Id | Check | Passes when |
|---|---|---|
| L0 (input) | The hours rows that every project run adds together | no added row is a part of another added row (for example a row for a sub-group of workers) |
| L1 (identity) | Corrected hours behind final purchases, all buying regions | add to the corrected hours worked within 0.1% |
| L2 (level) | People employed in the table, world | between 3,100 and 3,800 million. The ILO counts 3,448 million |
| L3 (level) | Germany, corrected hours | between 52 and 63 billion. ILO workers × Penn World Table hours give 57 |
| L4 (level) | World, corrected hours | between 6,860 and 7,625 billion. The report said the total may be 5% to 10% too high |
| L5 (level) | United States, hours a person gets ÷ hours worked for each person | between 1.75 and 2.10. It was 1.74 |
| L6 (level) | Germany, the same ratio | between 1.75 and 2.20. It was 1.71 |

**What it cannot show.**

- Whether the national-accounts figure is right for each country. The Penn World Table figure for Mexico (1,640) is far below the figure that other sources give for Mexico. The run prints the factor of every country so that a doubtful one can be seen.
- Hours in the five "rest of" regions. They are not changed, so a fault there stays.
- The faults of single rows (US farms, fishing, water supply). They stay as they are.

## Declared before the run (2026-12-19): Mexico repaired, and every hours figure with paid leave taken out

**Why.** A second source was read for the hours a worker a year. It supports the Penn World Table for every country it has, except Mexico. The author's standing ruling is that a doubtful input for a major producer is repaired with a second source, marked, and kept. The run also puts every hours figure of the project on the hours with paid leave taken out. Until now only the table of hours by buying region used them.

| Input | Measured or assumed | Source |
|---|---|---|
| Hours a worker a year, 44 countries, 2022 | Published | Penn World Table, on [Our World in Data](https://ourworldindata.org/grapher/annual-working-hours-per-worker?tab=table&time=2022). All 44 values in `hours_per_worker.py` were compared again with the series on 2026-12-19, and all 44 match |
| Hours a worker a year, 37 of the 44 countries (36 for 2022; Turkey for 2021) | Published | OECD, "Average annual hours actually worked per worker", total employment, read from the [OECD data service](https://www.oecd.org/en/data/indicators/hours-worked.html) on 2026-12-19 |
| The repair rule | **A rule of this run, not a measurement** | Where the Penn World Table figure differs from the OECD figure by more than 10%, the OECD figure is used and the country is marked |
| The other inputs | As in the run above | |

**What the comparison showed, before the run.** For 36 countries the two sources differ by 3% or less. Japan is the largest of these: 1,652 against 1,607. Turkey: 1,732 in both sources for 2021. **Mexico: 1,640 in the Penn World Table and 2,246 in the OECD series, 27% apart.** The table's own figure for Mexico is 2,262. So the rule changes one country.

**Known before the run, so not predictions.** The totals of the earlier corrected run (world 7,312 billion hours; the ten essentials 78.5% of the hours behind final purchases; ten countries' paid hours 4,053 billion).

| Id | Check | Passes when |
|---|---|---|
| M1 (level) | Mexico's factor | between 0.98 and 1.00. It was 0.73 |
| M2 (level) | World hours, corrected | between 7,340 and 7,352 billion. It was 7,312; Mexico adds about 34 |
| M3 (level) | World hours for each person a year | between 928 and 931. It was 925 |
| M4 (level) | United States, hours a person gets ÷ hours worked for each person | between 1.78 and 1.83. It was 1.79. Goods from Mexico now hold more hours |
| M5 (level) | Germany, corrected hours, and Germany's ratio | 57.3 billion as before; ratio between 1.95 and 1.98 |
| L0 to L3 | As in the run above | as above |
| F1 (level) | Crop hours with suppliers, world | between 1,130 and 1,203 billion. The table as it is gives 1,203 |
| F2 (share) | Share of crop hours on the line "food for people" | between 66% and 70%. It was 68% |
| F3 (level) | Hours behind food above the need | between 290 and 332 billion. It was 332 |
| F4 (level) | Hours to grow one person's food energy for a year | Canada between 2.5 and 3.5 (was 3.1). Africa outside South Africa between 184 and 188 (was 187) |
| C1 (share) | Each category's share of the world's hours worked | moves by no more than 1.0 percentage point against the table as it is |
| C2 (share) | The ten essentials, share of the hours behind final purchases | between 77.5% and 79.5% |

**What it cannot show.**

- Whether the OECD figure for Mexico is right. It is close to the table's own figure and to the figures of earlier years (2,228 to 2,258 for 2018 to 2023).
- The seven named countries that the OECD series does not have (China, India, Brazil, Russia, Indonesia, South Africa, Taiwan). They keep the Penn World Table figure with no second source from this run.
- The one-factor-for-a-country assumption, the "rest of" regions, and the faults of single rows stay as they were.

## Declared before the check (2026-12-19): the paid-leave factors against the total hours of the national accounts

**Why.** The author chose to test the hours against a second kind of source before the new peer ratios go into any document. A first reading gave a warning. The OECD's same-method count (the "simplified component method", read in an article of the UK Office for National Statistics) puts Germany's hours a worker 6.4% above Germany's official figure for 2016.

**What may be wrong in the factor.** The factor in use is: hours a worker of the national accounts ÷ the table's hours a worker. That is right only if the national accounts and the table count the same number of workers. If the national accounts count more workers (for example people with small jobs), their hours a worker are lower for that reason, and the factor takes too much out.

**The test.** For each country with a figure: total hours actually worked in the national accounts for 2022 ÷ the table's total hours. Call it the total-hours factor. Sources: Eurostat, national accounts employment data (hours worked, total economy, domestic concept), and the OECD for countries outside the European Union.

| # | Kind | Declaration | It fails if |
|---|---|---|---|
| T1 | Level | Germany's total-hours factor is between 0.79 and 0.83 (expected about 0.81: about 61 billion hours against 75.7). The factor in use is 0.757 | outside the range |
| T2 | Rule | A country's factor in use **is supported** if it is within 0.03 of its total-hours factor, and **is not supported** if the gap is larger | (a rule, not a prediction) |
| T3 | Level | The national accounts count more workers than the table in Germany (about 45.6 million against 42.7) | the two counts are within 2% |
| T4 | Open | For the United States, Japan, France and Sweden no prediction is made | |

**What follows, decided before the data are read.** If the factors of countries with more than a quarter of the 44 named countries' hours are not supported, the factors are replaced by the total-hours factors where they exist, and every hours figure is run again. The figures put into the report, the short paper and the Overview on 2026-12-19 are then corrected again, and the author is told before anything is published.

**What it cannot show.** Whether the national accounts measure hours the same way in every country; the OECD says they do not. The check removes one known fault (two different counts of workers) and not the others.

### What the check showed (2026-12-19), and the run declared from it

**Read at the source:** total hours worked and persons employed in the national accounts for 2022, for 29 European countries (Eurostat, `nama_10_a10_e`, total economy, domestic concept) and for 18 OECD countries (OECD productivity database, measures HRSTO and EMP).

| # | Result |
|---|---|
| T1 | **HELD.** Germany's total-hours factor is 0.813 (61.5 billion hours against 75.7). The factor in use was 0.757 |
| T2 | **The factor in use is not supported in 18 of 29 European countries**, with 248 of their 402 billion table hours. In 16 of the 18 it takes too much out. For the 29 together the factor in use is 0.842, and the national accounts' totals give 0.892. For the United States: 0.900 in use, 0.864 by the totals (286.8 billion hours against 331.9) |
| T3 | **HELD.** Germany: 45.6 million workers in the national accounts, 42.7 million in the table |
| T4 | Japan 0.802 by the totals against 0.808 in use (supported). France 0.825 against 0.799 (supported, gap 0.026). Sweden 0.826 by the OECD's hours and 0.913 by Eurostat's, against 0.795 (not supported) |

**Two causes.** (1) The national accounts and the table count different numbers of workers. (2) For some countries two official sources give different hours a worker: Sweden 1,436 (OECD) and 1,584 (Eurostat), Poland 1,818 and 2,037, Austria 1,437 and 1,537, Portugal 1,720 and 1,856. The OECD uses its own same-method estimate for these countries.

**The rule as written was not met, and the factors are changed all the same.** The countries whose factor is not supported hold about 11% of the 44 named countries' hours, below the quarter that was declared, because China and India have no second figure. Among the countries that have one, about half of the hours are not supported. The fault is in the method, so it is repaired.

## Declared before the run (2026-12-19): the hours a worker with the national accounts' count of workers

**The repaired rule.** Corrected hours of a country = hours a worker of the national accounts × the national accounts' count of workers. The count of the national accounts is used where it is within 10% of the table's count. Where it is further away (Greece, Luxembourg, Cyprus, Mexico) or was not read (China, India, Brazil, Russia, Indonesia, South Africa, Taiwan), the table's count is used, as before. **The 10% limit is a rule of this run and not a measurement.**

| # | Kind | Declaration | It fails if |
|---|---|---|---|
| H1 | Level | Germany's factor is between 0.80 and 0.82 | outside |
| H2 | Level | The United States' factor is between 0.855 and 0.875 | outside |
| H3 | Level | World hours are between 7,330 and 7,380 billion. They were 7,346 | outside |
| H4 | Level | Peer ratio Germany ÷ United States, every payer: between 0.80 and 0.85. It was 0.781 with the factor in use and 0.836 in the table as it is | outside |
| H5 | Level | Germany's middle fifth: between 930 and 990 hours a person a year (914 in the Overview of 2026-12-19; 1,048 in the table as it is). The Netherlands: between 1,380 and 1,440 | outside either |
| H6 | Open | Whether the French and Swedish methods have an upper edge again. No prediction | |
| L0 to L3, M1 | As before | as before | |

**What it cannot show.** Whether the count of workers in the national accounts is the right one for each country. Whether the hours a worker are comparable between countries.

## Declared before the run (2026-12-22): hours by food group, a range for the food above the need, hunger inside a region, and 400 g of fruit and vegetables

**Written before `food_groups.py` printed any figure.** Seen before: every figure in the earlier transcripts of this folder. That includes the farm hours for each million kilocalories by crop product for the world (RESULTS.md: rice 40, wheat 29, other cereals 6, the lump of vegetables, fruit and nuts 339) and the table of food above the need by buying region. Checks that rest on those figures are marked *weak*.

**Why.** The report sets the hours behind food above the need (323 billion, with paid leave taken out) beside the hours of the missing teachers and health workers. The author rejected the comparison. Three objections: (a) vegetables, fruit and herbs take far more work for each kilocalorie than grain, sugar and oil, so food above the need made of cheap calories has far fewer hours behind it; (b) farming in poor regions takes many hours, and a region's average hides hungry people; (c) US farm hours in the table are too low.

**Terms used below.**

- **Hours** are hours worked with paid leave taken out (the `--pwt` hours), with suppliers: the farm's own hours plus the hours of the people who made its fuel, fertiliser and machines.
- **Need** is 2,353 kilocalories a person a day. **Supply** is the food that reaches the shop, from the FAO food balance sheets.
- **Food above the need** in a region is supply minus need, for each person. It is the food that would be left if the food were shared out evenly inside the region.
- **A group's hours for each kilocalorie** is the group's hours divided by the group's kilocalories.

**What the run does.**

1. **Hours by crop group, where the crop is grown.** It divides each region's crop hours by the tonnes and kilocalories that region grows, group by group. Regions: world, United States, the 27 countries of the European Union, China, India, Africa outside South Africa, Brazil.
2. **A range for the hours behind food above the need, where the food is bought.** It splits each region's food hours into eleven food groups. It then counts the hours behind the region's food above the need in three ways: with today's convention (the food above the need has the mix of all food), with the cheapest calories first, and with the costliest calories first.
3. **Hunger inside a region.** It tests whether a reserve for the people below the need changes today's figure. It then counts what is left above the need if a region must keep a reserve of R kilocalories a person a day because food is not shared evenly.
4. **400 g of fruit and vegetables a day.** It counts the hours a person a year that 400 g a day takes at the region's hours for each kilogram, beside the hours behind the fruit and vegetables at the shop now.

**Inputs.**

| Input | Measured or assumed | Source |
|---|---|---|
| Crop hours with suppliers, by region and crop product; hours behind final purchases, by buying region and product; final spending in euros | Measured (with the faults named in RESULTS.md) | `world_hours_pwt_result.json` |
| Food hours bought, supply and population by buying region | Measured, saved by an earlier run | `food_hours_by_line_pwt_result.json` |
| Tonnes grown, tonnes and kilocalories at the shop, population, by country and item | Compiled by the FAO | `06-simulation/data/fao/fbs_2022.csv` |
| Tonnes grown, by region and crop class (for the check of totals) | Measured, from FAO production figures | EXIOBASE 3 material account, `material/F.txt` in `IOT_2022_pxp.zip` |
| Output in euros, by region and product (for a check of the table's split between crops) | Measured | EXIOBASE 3, `x.txt` |
| Kilocalories in 100 g of each raw crop | Published | FAO Food Balance Sheets handbook, annex I (`RAW` in `food_balance.py`) |
| The people who go hungry: 8.2% of the world in 2024; more than 20% in Africa | Published | WHO and four other UN agencies, 2025, as written in `02-research/Data_essentials-evidence-tables.md`. **No figure by region or depth of the food deficit is on this computer** |
| 400 g of fruit and vegetables a person a day | Published (WHO) | Named in the request; not read from a file in this run |
| A minimum of 1,800 kilocalories a person a day, below which a person counts as hungry | **Assumed.** A round figure near the FAO's minimum dietary energy requirement, which differs by country. Not read from a file |
| How food is spread between the people of a region | **Assumed:** a log-normal spread, with a coefficient of variation (spread ÷ average) of 0.20 to 0.35 | A model, not a measurement |

**The groups, where the crop is grown.**

| Group | Products of the table | FAO items |
|---|---|---|
| Cereals | Paddy rice; Wheat; Cereal grains nec | Cereals (2511 to 2520, 2807) |
| Roots, pulses, nuts, vegetables and fruit (**one product in the table**) | Vegetables, fruit, nuts | Starchy roots (2531 to 2535), pulses (2546 to 2549), tree nuts (2551), vegetables (2601 to 2605), fruit (2611 to 2625) |
| Oil crops | Oil seeds | Oilcrops (2552 to 2570) |
| Sugar crops | Sugar cane, sugar beet | Sugar cane, sugar beet (2536, 2537) |

**The table has one product for roots, pulses, nuts, vegetables and fruit.** It cannot say how the hours split inside it. Two conventions are printed, and neither is a measurement:

- **K:** inside the product, hours go with kilocalories. Every part has the same hours for each kilocalorie.
- **T:** inside the product, hours go with tonnes. Every part has the same hours for each kilogram.

**The groups, where the food is bought.** Cereals (products 1, 2, 3, 49); roots, pulses, nuts, vegetables and fruit (4); oil crops and oils (5, 47); sugar crops and sugar (6, 50); coffee, tea, cocoa and spices (8); meat (9 to 12, 43 to 46); eggs and other animal products (13); milk (14, 48); fish (19, 53); drinks (52, beside the FAO's alcoholic drinks); food products not named elsewhere (51, beside the FAO's "miscellaneous"). Shop and wholesale hours go to the groups by their share of spending on goods, as in the earlier runs.

**Product 51 ("food products nec") is bread, flour, pasta, sweets, ready meals and more.** The FAO counts their kilocalories under the crop they came from. Two conventions, neither a measurement:

- **Main:** product 51's hours are spread over the plant groups in proportion to their kilocalories.
- **Variant:** all of product 51's hours go to cereals.

A third variant splits the roots-to-fruit group by tonnes at the shop (convention T).

**The three cases for the food above the need.** Each region keeps its own kilocalories above the need. Only the hours behind them change.

- **Today's convention (the upper case of the request):** the food above the need has the mix of all the region's food.
- **Cheapest first (the lower case):** the food above the need is the region's cheapest food in hours for each kilocalorie, group by group.
- **Costliest first (printed for reference only):** the food above the need is the region's costliest food in hours for each kilocalorie.

**The reserve.** R is the extra supply, in kilocalories a person a day, that a region keeps because food is not shared evenly. The share above the need becomes (supply − need − R) ÷ supply, or zero. R = 0, 200, 400, 600, 800 and 1,000. A model gives R: the supply at which no more than 2.5% of people get less than 1,800 kilocalories, minus the need.

**The United States.** Printed twice: as in the table, and with its farm hours multiplied by 3.6 (the rough repair in RESULTS.md).

**The check of totals, before a per-tonne figure is combined with a count from another source.** FAO tonnes grown against the table's tonnes grown, by group, for the world. If a group differs by more than 10%, its per-kilogram figures are printed from both sources and marked.

| Id | Kind | Declaration | It fails if |
|---|---|---|---|
| FG1 | Identity | In every region the groups' hours add to the region's food hours bought, and the groups' kilocalories add to the region's food supply | either is more than 0.1% off |
| FG2 | Identity | Today's convention, from the groups, gives the world 323.2 billion hours above the need | outside 322.7 to 323.7 |
| FG3 | Input | FAO tonnes grown and the table's tonnes grown, world, for each of the four crop groups | any group more than 10% apart |
| FG4 | Level, *weak* | World cereals: hours with suppliers for each million kilocalories | outside 15 to 45 |
| FG5 | Level, *weak* | World roots-to-fruit product: hours for each million kilocalories; and that figure ÷ cereals | outside 250 to 500; ratio outside 5 to 20 |
| FG6 | Level | The roots-to-fruit product takes at least 3 times the hours of cereals for each kilocalorie | true in fewer than 5 of the 6 named regions |
| FG7 | **Level (size)** | Cheapest first, main convention, world: hours behind the food above the need | outside 80 to 200 billion (today's convention: 323) |
| FG8 | Level | Cheapest first, China, as a share of China's 107.8 billion | outside 20% to 60% |
| FG9 | Level | Costliest first, world | outside 450 to 900 billion |
| FG10 | Identity | With a log-normal spread (CV 0.20 to 0.35), the food eaten above the need by the people above it, minus the shortfall of the people below it, equals supply minus need. So a reserve for the people below the need, taken from the others' surplus, leaves today's figure as it is | more than 0.5% of supply off, for any CV or supply tested |
| FG11 | Level, *weak* | Reserve R = 400, today's mix: world hours above the need. It can be worked out by hand from the table in RESULTS.md | outside 100 to 170 billion |
| FG12 | **Level (size)** | Reserve R = 400, cheapest first: world | outside 25 to 90 billion |
| FG13 | Level (a check of the code) | At CV 0.30, the supply at which 2.5% get less than 1,800 kilocalories. By hand: 3,341 | outside 3,330 to 3,350 |
| FG14 | **Level (size)** | 400 g of fruit and vegetables a day, hours a person a year: at India's hours per kilogram, under both K and T; at the European Union's, under both; at the world's, under T | India outside 25 to 120; EU 15 or more; world outside 15 to 80 |
| FG15 | Level, *weak* for the world (two of its items were seen) | Fruit and vegetables at the shop, grams a person a day | Africa outside South Africa 400 or more; world below 400 |

**What it cannot show.**

- **How the hours split inside the roots-to-fruit product.** K and T are conventions. The truth can lie outside both: pulses, for example, can take more hours a tonne than vegetables.
- **Whether the table's split of a region's farm hours between crop products is right.** RESULTS.md found it rough (China's wheat and Africa's other cereals). A diagnostic prints hours for each euro of output by crop product, so that a cell with almost no hours can be seen.
- **Work that the labour statistics miss:** unpaid family farm work, and farm workers without papers. The US repair (× 3.6) is rough.
- **How food is really spread inside a region.** No measured spread is on this computer. The log-normal spread and the 1,800 minimum are assumptions.
- **What a healthy diet needs beside energy and 400 g of fruit and vegetables:** protein, fat, vitamins, freshness, variety.
- **Food thrown away after the shop door**, and the inedible parts of fruit and vegetables in the shop weight.

## Declared before the run (2026-12-22, later): fruit and vegetable supply

**Why.** The research review `02-research/Report_essentials-counting-review.md` (section 1) quotes fruit and vegetable figures that an earlier helper worked out in scripts that were not kept. The review marks them as measured. So they must come from a script in this folder that anyone can run again: `fruit_veg_supply.py`.

**Written before `fruit_veg_supply.py` was run.** Seen before: the earlier helper's figures (below), and the FAO group rows for the areas named here. Those rows were printed once while the item codes were looked up. So FV1 to FV3 check that the script gives the same numbers; they are not blind forecasts. FV4 to FV7 are about rows that were not printed.

**Terms used below.**

- **At the shop** is the FAO's *food supply*: the food that reaches shops and kitchens, before what people throw away at home. FAO element 645, kilograms a person a year, turned into grams a day by × 1,000 ÷ 365.
- **Vegetables** is FAO item group 2918 (items 2601 tomatoes and products, 2602 onions, 2605 other vegetables). Potatoes and pulses are not in it.
- **Fruit** is FAO item group 2919, "Fruits - Excluding Wine" (items 2611 to 2625). Plantains are in it.
- **Production ÷ domestic supply** is tonnes grown in the area ÷ tonnes used in the area (FAO elements 5511 and 5301). Below 1, the area brings in more than it sends out.

**Input.** The FAO food balance sheets, read straight from the bulk file `06-simulation/data/fao/FoodBalanceSheets_E_All_Data_Normalized.zip`, rows for 2022. Compiled by the FAO. Most rows carry flag E (estimated).

**The earlier helper's figures.** Fruit and vegetables, grams a person a day: world 643, Africa 369, Eastern Africa 282, Southern Asia 385. The European Union (27) against the US: vegetables 376 and 350 g; fruit 290 and 497 g; sugar and sweeteners 397 and 594 kcal; vegetable oils 517 and 763 kcal; all food 3,555 and 3,930 kcal. Production ÷ domestic supply: EU 0.85 vegetables, 0.80 fruit, 0.63 oil crops; US 0.68, 0.29 and 1.69; Germany 0.21 vegetables, 0.29 fruit.

| Id | Kind | Declaration | It fails if |
|---|---|---|---|
| FV1 | **Level (size)**, *weak* (seen) | World fruit and vegetables at the shop | outside 600 to 700 g a person a day |
| FV2 | Level, *weak* (seen) | Africa, Eastern Africa and Southern Asia are each below 400 g; Eastern Africa is the lowest of the areas printed | any of the three is 400 g or more, or another area is lower than Eastern Africa |
| FV3 | Reproduction, *weak* (seen) | Every one of the earlier helper's 22 figures comes back | any gram or kilocalorie figure more than 1 apart, or any ratio more than 0.01 apart |
| FV4 | Level (not seen) | Brazil's "Oranges, Mandarines" exports are above 3 million tonnes. Brazil sells most of its oranges abroad as juice, so a figure this high means juice is counted at the weight of the fresh fruit it was pressed from | 3 million tonnes or less |
| FV5 | Level (not seen) | No item of the food balance sheets is a juice: no item name in the FAO item list contains "juice" | any item name contains "juice" |
| FV6 | **Level (size)** (not seen) | In the US, "Oranges, Mandarines" and "Apples and products" (the two items that hold most fruit juice) together are a share of all fruit by weight | outside 25% to 60% |
| FV7 | Identity (not seen) | For vegetables, fruit and oil crops in every area printed: production + imports − exports − stock added = domestic supply | more than 1% off in any area and group |

**Self-tests (`--test`), each of which can fail.** T1: the items add to the group, for vegetables and fruit, in every area (kilograms a person, production and domestic supply), within 0.5%. T2: grams from element 645 equal food tonnes (element 5142) ÷ population, within 1%. T3: the kilocalories of every single item add to the FAO "Grand Total" within 1%, for the world, the EU and the US. T4: plant products plus animal products equal the Grand Total within 1%. T5: the identity of FV7. T6: the conversion by hand: 36.5 kg a year is 100 g a day. T7: every 2022 row read from the bulk file equals the same row of `fbs_2022.csv`, the cut copy the other scripts read.

**What it cannot show.**

- **What people eat.** Food at the shop includes what is thrown away at home, and peel, stones and cores.
- **How much of the fruit is juice.** The food balance sheets fold juice, tins and paste back into the fresh item. A separate juice figure needs the FAO's supply and use accounts, which are not on this computer.
- **Where imports come from, or in which season.** A ratio below 1 says only that the area uses more than it grows.
- **Hours.** These are tonnes and kilocalories. No hours are counted here.
- **Who inside an area gets the food.** An area's figure is an average over all its people.
