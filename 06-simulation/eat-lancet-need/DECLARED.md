# Declared before the first run (2026-12-23)

Request: sr-20261222-need-by-food-group-against-supply-by-region-

Need used: the 2019 EAT-Lancet reference (Willett and others 2019, Table 1), as the request gives it.
The 2025 summary PDF was not read: this machine has no PDF reader for it (Blocked, see the report).

Supply: FAO 2022 food supply at the shop (element 5142, food tonnes), by item. Hours: food_groups.py
rates, hours worked with paid leave taken out (PWT), main convention. Roots-to-fruit hours are one
product in the table, so two conventions: K (hours follow kilocalories) and T (hours follow tonnes).

| # | Declared outcome | Kind |
|---|---|---|
| D1 | Africa outside South Africa: vegetable supply is 50 to 200 g a person a day, so short of 300 g by 100 to 250 g | LEVEL |
| D2 | World: fruit plus vegetables supply is 550 to 750 g a day, so ABOVE the 500 g need by 50 to 250 g | LEVEL |
| D3 | The need's kilocalories (need grams x the world's FAO kcal per gram of each group) add to 2,000 to 3,000 kcal a day | LEVEL |
| D4 | EU-27 and US red-meat supply (cattle, sheep, pig) is at least 3 times the 14 g need | LEVEL (ratio, with grams beside it) |
| D5 | Africa outside South Africa has the lowest vegetable supply of the six regions | CHANGE (can fail: Brazil or India may be lower) |
| D6 | Fruit plus vegetables is SHORT of 500 g in Africa outside South Africa | CHANGE |
| D7 | World hours a year to close every shortfall, summing only the shortfalls and offsetting nothing, are 20 to 300 billion under K and under T | LEVEL |
| D8 | Whole-grain need (232 g) is met on total cereals (a loose test: FAO cereals are mostly refined) in every region but the EU-27 | CHANGE (can fail) |
| D9 | The shortfall hours under K and under T differ by a factor of more than 2 for at least one region (the one-product problem matters) | CHANGE |

What each would mean:
- D1/D6 fail: the essentials report's "too few fruit and vegetables" does not hold for Africa on FAO supply.
- D2 fails (world below 500 g): the world as a whole is short, which is stronger than the report says.
- D3 outside range: the grams-to-kcal method is broken, and the kcal columns are not to be quoted.
- D7 outside range: the closing-hours claim is not at that scale.
