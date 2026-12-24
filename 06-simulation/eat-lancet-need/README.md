# eat-lancet-need

The EAT-Lancet 2019 reference diet (grams a person a day, 13 groups) set against FAO 2022 food supply at the shop, by group, for the world and six regions. Gives surplus and shortfall in grams, kilocalories and hours, and the hours a year that closing every shortfall would take, under two readings (K: hours follow kilocalories; T: hours follow kilograms) of the table's one roots-to-fruit product.

Extends `../essentials-by-category/` (imports `food_groups.py`, `food_balance.py`, `food_hours_by_line.py`). Reads `../data/`; writes only this folder.

```
python -I need_by_group.py --test    # self-tests S1 to S8
python -I need_by_group.py           # tables, declared outcomes D1 to D9; writes need_by_group_result.json
```

Declared outcomes: `DECLARED.md`. Results and what they do not show: `RESULTS.md`. No random numbers.
