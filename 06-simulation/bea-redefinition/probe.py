"""Probe: does BEA ITA reproduce the BLS ERM from BEA MAKE/USE? (exploratory)"""
import csv
import io
import os
import zipfile

import numpy as np
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
z = zipfile.ZipFile(os.path.join(DATA, "io_full.zip"))


def sheet(n, name="2023"):
    wb = openpyxl.load_workbook(io.BytesIO(z.read(n)), read_only=True, data_only=True)
    ws = wb[name] if name in wb.sheetnames else wb[wb.sheetnames[0]]
    return [r for r in ws.iter_rows(values_only=True)]


V = np.array([[float(x) for x in r[1:]] for r in sheet("IONom/NOMINAL_MAKE.xlsx")[1:] if r[0] is not None])
us = [r for r in sheet("IONom/NOMINAL_USE.xlsx")[1:] if r[0] is not None]
U_full = np.array([[float(x or 0) for x in r[1:]] for r in us])
U = U_full[:176, :176]
g = V.sum(1)
q = V.sum(0)
print("zero g:", np.where(g <= 0)[0] + 1, "zero q:", np.where(q <= 0)[0] + 1)
print("U row 177 (value added?) sum", U_full[176, :176].sum(), "min g", g.min(), "min q", q.min())
ERM = np.array([[float(x) for x in r[1:]] for r in list(csv.reader(open(os.path.join(DATA, "erm_full", "NOMINAL_DOMEMPREQ_2023.csv"))))[1:]])
print("ERM colsum range", ERM.sum(0).min(), ERM.sum(0).max(), "ERM zero rows", np.where(ERM.sum(1) == 0)[0] + 1)

act = np.where((g > 0) & (q > 0))[0]
Va, Ua = V[np.ix_(act, act)], U[np.ix_(act, act)]
ga, qa = g[act], q[act]
B = Ua / ga[None, :]
D = Va / qa[None, :]
n = len(act)
TR_ita = D @ np.linalg.inv(np.eye(n) - B @ D)
E = ERM[np.ix_(act, act)]
# least-squares row scale e_i
e = (E * TR_ita).sum(1) / (TR_ita * TR_ita).sum(1)
fit = e[:, None] * TR_ita
rel = np.linalg.norm(fit - E) / np.linalg.norm(E)
print("ITA: relative Frobenius error of rank-1-per-row fit:", rel)
cs_fit, cs_erm = fit.sum(0), E.sum(0)
print("colsum rel err: median", np.median(np.abs(cs_fit - cs_erm) / cs_erm), "max", np.max(np.abs(cs_fit - cs_erm) / cs_erm))
# the same, with a plain industry-by-industry reading for comparison
Aii = D @ B
TR_ii = np.linalg.inv(np.eye(n) - Aii)
e2 = (E * TR_ii).sum(1) / (TR_ii * TR_ii).sum(1)
print("industry-by-industry reading err:", np.linalg.norm(e2[:, None] * TR_ii - E) / np.linalg.norm(E))
