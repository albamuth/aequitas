"""Print the shape of the BEA MAKE / USE / output tables (2023), read in place from io_full.zip."""
import io
import os
import zipfile

import numpy as np
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(os.path.dirname(HERE), "data", "io_full.zip")

z = zipfile.ZipFile(ZIP)


def sheet(n, name="2023"):
    wb = openpyxl.load_workbook(io.BytesIO(z.read(n)), read_only=True, data_only=True)
    ws = wb[name] if name in wb.sheetnames else wb[wb.sheetnames[0]]
    return [r for r in ws.iter_rows(values_only=True)]


for n in ["IONom/NOMINAL_COMOUTPUT.xlsx", "IONom/NOMINAL_INDOUTPUT.xlsx"]:
    rows = sheet(n)
    print(n, len(rows))
    for r in rows[:3]:
        print("  ", r[:8], r[-3:])
mk = sheet("IONom/NOMINAL_MAKE.xlsx")
us = sheet("IONom/NOMINAL_USE.xlsx")
V = np.array([[float(x) for x in r[1:]] for r in mk[1:] if r[0] is not None])
print("make", V.shape, "row0 hdr", mk[0][:3], mk[0][-2:])
print("use hdr", us[0][:3], us[0][-3:], len(us))
U = np.array([[float(x or 0) for x in r[1:]] for r in us[1:] if r[0] is not None])
print("use", U.shape)
print("V rowsum[:5]", V.sum(1)[:5], "colsum[:5]", V.sum(0)[:5])
print("U colsum[:5]", U[:, :176].sum(0)[:5], "last col [:5]", U[:5, -1], "col176[:5]", U[:5, 176 - 1])
print("total V", V.sum(), "total U last col", U[:, -1].sum(), "U 176 cols", U[:, :176].sum())
