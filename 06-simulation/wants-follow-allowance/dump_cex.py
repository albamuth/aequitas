"""Helper: print the top-level 'Mean' rows of CE 2023 Table 1101 (by name), to check names."""
import sys
import warnings
import openpyxl
warnings.simplefilter("ignore")
wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
ws = wb.worksheets[0]
rows = [[c for c in r] for r in ws.iter_rows(values_only=True)]
for i, r in enumerate(rows):
    nxt = rows[i + 1] if i + 1 < len(rows) else []
    if r and isinstance(r[0], str) and nxt and nxt[0] == "Mean" and i > 50:
        print(i, repr(r[0].strip()), [x for x in nxt[1:7]])
    if i > 400:
        break
