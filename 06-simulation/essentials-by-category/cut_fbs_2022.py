#!/usr/bin/env python3
"""
cut_fbs_2022.py -- cut the 2022 rows out of the FAOSTAT Food Balances bulk file.

Download (65 MB, kept on this computer only, never published):
  https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data_(Normalized).zip
Save it as 06-simulation/data/fao/FoodBalanceSheets_E_All_Data_Normalized.zip

Run:  python -I cut_fbs_2022.py     # writes 06-simulation/data/fao/fbs_2022.csv
Standard library only; run with -I because the input is a downloaded file.
"""
import csv
import io
import os
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
FAO = os.path.join(os.path.dirname(HERE), "data", "fao")
z = zipfile.ZipFile(os.path.join(FAO, "FoodBalanceSheets_E_All_Data_Normalized.zip"))
f = io.TextIOWrapper(z.open("FoodBalanceSheets_E_All_Data_(Normalized).csv"), encoding="latin-1")
r = csv.reader(f)
next(r)
with open(os.path.join(FAO, "fbs_2022.csv"), "w", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    w.writerow(["area_code", "area", "item_code", "item", "element_code", "element", "unit", "value", "flag"])
    n = 0
    for row in r:
        if row[9] == "2022":
            w.writerow([row[0], row[2], row[3], row[5], row[6], row[7], row[10], row[11], row[12]])
            n += 1
print(n, "rows for 2022")
