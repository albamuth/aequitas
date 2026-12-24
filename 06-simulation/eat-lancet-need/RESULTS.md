# Need by food group against supply, by region — results (2026-12-23)

## 1. The question

> "Need by food group against supply, by region (tests essentials report 0.14, sections 2 and 3: too many calories, too few fruit and vegetables). Take the EAT-Lancet reference diet in grams a person a day by food group … For the world and the regions of food_groups.py (EU-27, US, China, India, Africa outside South Africa, Brazil), set FAO 2022 food supply by group … against the need, in grams, kilocalories and farm hours … Report the surplus and the shortfall by group, the hours behind each, and the hours a year that closing every shortfall would take."
> — request sr-20261222-need-by-food-group-against-supply-by-region-

**Need used: the 2019 reference as the request gives it** (Willett and others 2019, Table 1; thirteen figures, 1,324 g in all). The 2025 summary PDF at `02-research/files/essentials-review-2026-12/food/eat_lancet_2025_summary.pdf` was **not read**: no PDF reader is installed on this machine and the pages could not be rendered. So the 2025 figures, if they differ, are not tested here.

## 2. Outcomes declared before running (`DECLARED.md`)

| # | Declared | Came back |
|---|---|---|
| D1 (level) | Africa outside South Africa vegetable supply 50 to 200 g, short by 100 to 250 g | **HELD**: 174 g, short 126 g |
| D2 (level) | World fruit + vegetables 550 to 750 g | **HELD**: 646 g (need 500) |
| D3 (level) | Need's kcal 2,000 to 3,000 | **HELD**: 2,059 kcal. Near the bottom of the range, 18% under the paper's own 2,500 (section 5) |
| D4 (level) | EU-27 and US red meat at least 3× the 14 g | **HELD**: EU 151 g (10.8×), US 186 g (13.3×) |
| D5 (change) | Africa has the lowest vegetable supply of the six | **FAILED**: Brazil 139 g is lower than Africa 174 g |
| D6 (change) | Africa fruit + vegetables below 500 g | **HELD**: 360 g |
| D7 (level) | World closing hours 20 to 300 billion under K and T | **HELD**: K 292.0, T 64.9 billion (K is at the top edge) |
| D8 (change) | Cereals meet 232 g everywhere except EU-27 | **FAILED**: cereals meet 232 g in all six regions, EU-27 too (352 g) |
| D9 (change) | K and T differ by more than 2× for at least one region | **HELD**: EU 7.0×, US 7.9×, China 4.0× |

D5 and D8 were wrong guesses, and they are reported as wrong.

## 3. The numbers

Grams, kilocalories a person a day; hours in million hours a year (Mh) for the whole region. Hours are hours worked with paid leave taken out, chain hours with suppliers, main convention of `food_groups.py`. **K** = the hours of a product that holds many foods follow kilocalories; **T** = they follow kilograms. The table's roots-to-fruit product is one product, so the truth lies between K and T for vegetables, fruit, starchy vegetables, legumes and nuts; the same two readings are applied to every other group.

### Fruit and vegetables (the report's claim)

| Region | People, m | Veg g (need 300) | Fruit g (need 200) | Veg + fruit g (need 500) | Short, g |
|---|--:|--:|--:|--:|--:|
| World | 7,903 | 409 | 238 | 646 | none |
| EU-27 | 449 | 376 | 290 | 666 | none |
| US | 342 | 350 | 497 | 847 | none |
| China | 1,425 | 1,115 | 307 | 1,422 | none |
| India | 1,425 | 262 | 174 | 436 | veg 38, fruit 26 |
| Africa outside South Africa | 1,217 | 174 | 186 | 360 | veg 126, fruit 14 |
| Brazil | 210 | 139 | 288 | 427 | veg 161 |

Hours to close the fruit and vegetable shortfall: Africa outside South Africa **K 12.1, T 33.7 billion h a year** (9.9 or 27.7 h a person); India K 7.4, T 12.6 billion; Brazil K 0.28, T 0.69 billion. EU-27, US and China: nothing to close.

### Every group, every region: shortfall and its closing hours

Closing every shortfall (summing the shortfall of each group, offsetting nothing between groups; for "World" the shortfall is read on world totals, so it is smaller than the sum of the regions):

| Region | Groups short (grams short a day) | Closing hours, K, billion h/yr | Closing hours, T, billion h/yr | h a person, K / T |
|---|---|--:|--:|--:|
| World | dairy 9, legumes 54, nuts 31, fats 10 | 292.0 | 64.9 | 36.9 / 8.2 |
| EU-27 | legumes 67, nuts 4 | 12.5 | 1.8 | 27.8 / 4.0 |
| US | legumes 62, nuts 13 | 3.9 | 0.5 | 11.3 / 1.4 |
| China | dairy 156, legumes 70, nuts 24, fats 25, sugar 4 | 46.7 | 11.6 | 32.8 / 8.1 |
| India | veg 38, fruit 26, red meat 3, poultry 20, fish 4, legumes 33, nuts 38, fats 17 | 103.8 | 80.5 | 72.8 / 56.5 |
| Africa outside South Africa | veg 126, fruit 14, dairy 155, poultry 17, eggs 8, fish 5, legumes 40, nuts 34, fats 23 | 135.8 | 108.4 | 111.6 / 89.1 |
| Brazil | veg 161, fish 5, legumes 40, nuts 46 | 2.0 | 1.4 | 9.6 / 6.6 |

**Legumes are short in every region but the table shows (world 54 g, EU-27 67 g, US 62 g, China 70 g, India 33 g, Africa 40 g, Brazil 40 g), and nuts in every region too.** Dairy (China 156 g, Africa 155 g) and vegetables (Brazil 161 g, Africa 126 g) are larger shortfalls in those regions. World legume supply is 21 g against a 75 g need; nuts 19 g against 50 g.

### Surplus (excess over the need) in grams and hours, K / T, billion h a year

| Region | Largest surpluses in grams a day | Surplus hours K / T |
|---|---|--:|
| World | cereals 256, red meat 60 (74 supplied), sugar 43, starchy vegetables 140 | 675 / 682 |
| EU-27 | dairy 380, starchy veg 116, red meat 137, cereals 120, sugar 89 | 31 / 32 |
| US | dairy 377, fruit 297, red meat 172, sugar 150, poultry 118 | 15.5 / 16.3 |
| China | vegetables 815, cereals 367, starchy veg 139, red meat 128, fish 87 | 194 / 191 |
| India | cereals 273, starchy veg 37, sugar 34 | 84 / 84 |
| Africa outside South Africa | starchy veg 424, cereals 174, red meat 9 | 133 / 117 |
| Brazil | dairy 172, red meat 130, poultry 82, sugar 83, cereals 115 | 9.7 / 9.9 |

Per-group grams, kilocalories and hours for every region are in `need_by_group_result.json` and in the printed tables of `need_by_group.py`.

### Kilocalories

The need in kilocalories (need grams × the world's FAO kcal per gram of each group) is **2,059 kcal a day**. Group supply in kilocalories is in the JSON. The surplus is concentrated in cereals (world +675 kcal), red meat, sugar and fats; the shortfall is in legumes (−171 kcal) and nuts (−84 kcal) at world level. This is the report's "too many calories" in group form: the excess sits in cereals, meat, sugar, fats and dairy, while the shortfall is in legumes and nuts, with fruit and vegetables short only in India, Africa outside South Africa and Brazil.

## 4. What the result does for the essentials report 0.14 claims

- "Too few fruit and vegetables" **holds on FAO supply for India (436 g), Africa outside South Africa (360 g) and Brazil (427 g); it does not hold for the world (646 g), the EU-27, the US or China.** Vegetables alone are short in Brazil (139 g), Africa (174 g) and India (262 g).
- The shortage the data shows most widely is **legumes and nuts**, which the question did not name.

## 5. What this does not show

1. **Supply is not eating.** FAO food supply is what reaches the shop, before waste in the home and before the way food is spread across people. A region above the need on average still has people below it. Waste is not removed, so supply overstates intake in every row (surplus is partly waste).
2. **Whole grains are not tested.** FAO cereals are mostly refined. The 232 g need is for whole grains, so "cereals meet the need everywhere" is a statement about cereal tonnes only; the whole-grain share is unknown here. The same holds for dairy (milk equivalent, with cheese in it), fats (FAO groups vegetable oils and animal fats against EAT-Lancet unsaturated oils, palm oil, lard and tallow) and for red meat (cattle, sheep and pig, bone-in carcass weight on FAO's side).
3. **The need's kilocalories are derived, not taken from the paper.** They use the world's FAO kcal per gram of each group, and add to 2,059 kcal, against about 2,500 in the paper. The kcal columns of the need are therefore about 18% low and should be read as a comparison of groups, not as a diet's energy. The paper's own kcal per group (Table 1) were not available on this machine to check.
4. **The 2025 EAT-Lancet figures were not used.** The PDF could not be read here. If its grams differ from 2019, every shortfall and surplus moves.
5. **The hours are a range, and the range is wide.** K and T differ by 2 to 8 times in the EU-27, US and China, because vegetables and fruit hold few kilocalories per kilogram while legumes and nuts hold many. The table has one product for roots, pulses, nuts, vegetables and fruit, so neither convention is a measurement. The world K total (292 billion h) is driven by legumes and nuts (182 and 89 billion h), which K prices at 1.0 to 1.2 h a kilogram against 0.2 under T.
6. **Some rates are not credible.** Eggs read 0.002 to 0.003 h a kg in Africa and Brazil; cereals read 0.03 h a kg in Africa against 0.5 in India; India's fish reads 5.6 h a kg. These come from the table's product splits (the one "Animal products nec" product holds all eggs). The hours of those groups should not be quoted alone. They are small in the closing totals except India's fish.
7. **Meat poultry and red meat share one parent rate;** groundnuts (nuts) are priced as tree nuts; fat hours use the oil-crops-and-oils product, whose tonnes include oil seeds eaten whole. The closing hours do not include any hours for foods outside the thirteen groups (stimulants, spices, drinks, miscellaneous).
8. **Closing a shortfall is priced at today's average hours for the group.** More legumes or vegetables in a region that grows few would cost more than its average (land, water, trade). The US farm hours are known to be low by a factor of about 3.6 in food_groups.py (`US_REPAIR`); this run does not apply that repair, so US hours are probably low.
9. **Hours here are not debit, and are not a statement about any ledger.** They are hours of the work behind a food, from the table, with no weighting model.

## 6. Command and seed

```
python -I 06-simulation/eat-lancet-need/need_by_group.py --test    # eight self-tests, S1 to S8
python -I 06-simulation/eat-lancet-need/need_by_group.py           # tables, outcomes D1 to D9, writes need_by_group_result.json
```

No random numbers, so there is no seed. Inputs: `06-simulation/data/fao/fbs_2022.csv` and `06-simulation/data/exiobase/IOT_2022_pxp.zip` (read only); hours from `essentials-by-category/world_hours_pwt_result.json` and `food_hours_by_line_pwt_result.json`. The run takes under two minutes.
