# Essentials by category

**Purpose.** Count the hours of work in the world for each category of essentials: food, clothing, buildings, water, sanitation, health, education, transport, energy, materials. The author asked for this on 2026-12-18, in place of the "waste" framing of [`waste-by-sector/`](../waste-by-sector/README.md).

**Inputs.** EXIOBASE 3 for 2022, at `06-simulation/data/exiobase/IOT_2022_pxp.zip`, and the FAO food balance sheets for 2022. No assumed share. No simulated person.

**Files.**

| File | What it is |
|---|---|
| [DECLARED.md](DECLARED.md) | The checks, written before the run |
| `world_hours.py` | Reads the table. Writes the hours of all 200 products to `world_hours_result.json` |
| `categories.py` | Groups the 200 products into categories and prints the table |
| `food_hours_per_kcal.py` | Kilocalories in the food crops of each region (crop tonnes from the same table, energy from the FAO annex) and crop farm hours |
| `food_chain_rates.py` | Crop hours for each million kilocalories by region, farm alone and with suppliers |
| `cut_fbs_2022.py`, `food_balance.py` | Where the food goes, in kilocalories, from the FAO food balance sheets for 2022 (the FAO file is at `06-simulation/data/fao/`, on this computer only) |
| `food_hours_by_line.py` | Work hours on each line of the food balance, and the hours behind food above the need, by region |
| `physical_accounts.py` | World water, materials, land and home energy from the table's physical accounts |
| `unpaid_work.py` | Unpaid care and housework in 11 countries, beside paid hours |
| `hours_by_buyer.py` | Paid hours behind what one person gets in a year, by category and region. With `--pwt` it uses the hours of `hours_per_worker.py` |
| `hours_per_worker.py` | Takes paid leave and holidays out of the hours of the 44 named countries, with the hours a worker a year of the national accounts (Penn World Table) |
| `per_person_per_day.py` | Turns the saved results into figures for one person and one day. It measures nothing new |
| `agriculture_rows.py` | Adds farming, fishing and forestry in the table and sets the sum against the national count of people in agriculture. Output `AGRICULTURE_ROWS_RUN.txt` |
| `check_report_sums.py` | Re-adds 67 sums that the report states, from the inputs the report gives |
| `food_groups.py` | Hours by food group (where grown and where bought), a range for the hours behind food above the need, hunger inside a region, and 400 g of fruit and vegetables. Uses the hours with paid leave taken out. Output `FOOD_GROUPS_RUN.txt` |
| `fruit_veg_supply.py` | Fruit and vegetables at the shop in grams a person a day, the EU against the US, and production ÷ domestic supply, from the FAO food balance sheets for 2022 (read straight from the bulk file). Whether the fruit figure holds juice. Output `FRUIT_VEG_RUN.txt` |
| `--pwt` | An option of `categories.py`, the three food-hours scripts, `unpaid_work.py` and `hours_by_buyer.py`: use the hours with paid leave taken out |
| [RESULTS.md](RESULTS.md) | The result, with the failed check W1 |
| [CHANGELOG.md](CHANGELOG.md) | Changes |

**Run.**

```
python world_hours.py
python categories.py
python food_hours_per_kcal.py
python food_chain_rates.py
```

**Status.** Hours done are counted for every category. For food crops, hours for each kilocalorie are counted by region (checks K1 to K5 pass). One declared check (the level of the world total) failed, and its cause is not found. The physical side is in [the research note](../../02-research/Data_essentials-labour-by-category.md) and is done for food only.
