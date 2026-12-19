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
