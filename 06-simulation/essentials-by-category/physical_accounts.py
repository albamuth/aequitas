#!/usr/bin/env python3
"""
physical_accounts.py -- water, energy, materials and land in the world in 2022,
from the physical accounts of EXIOBASE 3, by the industry that uses them.

Reads only the small account files in the zip (no big parse). The groups are
those of categories.py.

Run:  python physical_accounts.py
"""
from __future__ import annotations

import io
import json
import os
import zipfile

import pandas as pd

from categories import GROUPS

HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(os.path.dirname(HERE), "data", "exiobase", "IOT_2022_pxp.zip")
OUT = os.path.join(HERE, "physical_accounts_result.json")
z = zipfile.ZipFile(ZIP)
O = json.load(open(os.path.join(HERE, "world_hours_result.json")))
PRODUCTS = O["products"]
GROUP_OF = {PRODUCTS[p - 1]: g for g, (prods, _, _) in GROUPS.items() for p in prods}


def account(name):
    F = pd.read_csv(io.BytesIO(z.read(f"{name}/F.txt")), sep="\t", header=[0, 1], index_col=0)
    FY = pd.read_csv(io.BytesIO(z.read(f"{name}/F_Y.txt")), sep="\t", header=[0, 1], index_col=0)
    by_prod = F.T.groupby(level=1, sort=False).sum().T          # rows x 200 products
    by_group = by_prod.T.groupby(GROUP_OF).sum().T              # rows x groups
    final = FY.sum(axis=1)                                      # used directly by final buyers (homes)
    return F, by_group, final


def top(series, n=8):
    s = series[series > 0].sort_values(ascending=False)
    return {k: float(v) for k, v in s.head(n).items()}


def main():
    out = {}
    # ---- water (Mm3 -> km3)
    F, G, fin = account("water")
    kinds = {}
    for row in F.index:
        k = " - ".join(row.split(" - ")[:2])
        kinds.setdefault(k, []).append(row)
    out["water_km3"] = {}
    print("WATER, cubic kilometres a year")
    for k, rows in kinds.items():
        ind = float(F.loc[rows].values.sum()) / 1e3
        hh = float(fin.loc[rows].sum()) / 1e3
        out["water_km3"][k] = dict(industries=ind, final_buyers=hh, by_group=top(G.loc[rows].sum() / 1e3))
        print(f"  {k:<42}{ind:9.0f}  + used by final buyers {hh:7.0f}")
    wd = [r for r in F.index if r.startswith("Water Withdrawal Blue")]
    print("  blue withdrawal by group:", {k: round(v) for k, v in top(G.loc[wd].sum() / 1e3, 10).items()})
    cons = [r for r in F.index if r.startswith("Water Consumption Blue")]
    print("  blue consumption by group:", {k: round(v) for k, v in top(G.loc[cons].sum() / 1e3, 10).items()})
    # ---- energy (TJ -> EJ)
    F, G, fin = account("energy")
    out["energy_EJ"] = {}
    print("\nENERGY, exajoules a year")
    for row in F.index:
        ind = float(F.loc[row].sum()) / 1e6
        hh = float(fin.loc[row]) / 1e6
        out["energy_EJ"][row] = dict(industries=ind, final_buyers=hh, by_group=top(G.loc[row] / 1e6, 30))
        print(f"  {row:<34}{ind:8.1f}  + final buyers {hh:7.1f}")
    row = "Energy use - Final"
    tot = float(F.loc[row].sum() + fin.loc[row]) / 1e6
    print("  final energy by using group, EJ and % (homes and private cars are 'final buyers'):")
    for k, v in top(G.loc[row] / 1e6, 30).items():
        print(f"    {k[:60]:<62}{v:7.1f}{100 * v / tot:6.1f}")
    print(f"    {'final buyers (homes, private cars)':<62}{float(fin.loc[row]) / 1e6:7.1f}{100 * float(fin.loc[row]) / 1e6 / tot:6.1f}")
    # ---- materials (kt -> billion tonnes)
    F, G, fin = account("material")
    cls = {}
    for r in F.index:
        k = r.replace("Domestic Extraction Used - ", "").split(" - ")[0]
        cls[k] = cls.get(k, 0.0) + float(F.loc[r].sum()) / 1e6
    out["materials_bn_t"] = cls
    print("\nMATERIALS EXTRACTED, billion tonnes a year")
    for k, v in cls.items():
        print(f"  {k:<60}{v:7.2f}")
    print(f"  {'total':<60}{sum(cls.values()):7.2f}")
    # ---- land (km2 -> million km2)
    F, G, fin = account("land")
    land = {r: float(F.loc[r].sum() + fin.loc[r]) / 1e6 for r in F.index}
    out["land_million_km2"] = land
    crop = sum(v for k, v in land.items() if k.startswith("Cropland - cropped"))
    fallow = sum(v for k, v in land.items() if k.startswith("Cropland - fallowed"))
    past = sum(v for k, v in land.items() if k.startswith("Permanent pastures"))
    print(f"\nLAND, million square kilometres: cropped {crop:.2f}, fallow cropland {fallow:.2f}, "
          f"pasture {past:.2f}, forest {land.get('Forest', 0):.2f}, built on {land.get('Artificial Surfaces', 0):.2f}")
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
