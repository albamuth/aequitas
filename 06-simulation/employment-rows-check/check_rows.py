#!/usr/bin/env python3
"""Reads employment/F.txt of EXIOBASE 3 (2022, pxp): persons, hours and hours a person for the
farm, fishing and water rows of every region. No random numbers, so no seed.
Run:  python -I check_rows.py          (prints the table, writes rows_result.json)
      python -I check_rows.py --test   (self-tests)
"""
import json
import os
import sys
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(os.path.dirname(HERE), "data", "exiobase", "IOT_2022_pxp.zip")
FISH = "Fish and other fishing products; services incidental of fishing (05)"
WATER = "Collected and purified water, distribution services of water (41)"
FARM_N = 15
NAT = {"US_farm": 2.71e6, "world_fish": 61.8e6, "EU_water": 407200}
EU27 = "AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()


def load():
    z = zipfile.ZipFile(ZIP)
    lines = z.read("employment/F.txt").decode().split("\n")
    reg = lines[0].split("\t")[1:]
    sec = lines[1].split("\t")[1:]
    rows = {}
    for l in lines[3:]:
        if l.strip():
            p = l.split("\t")
            rows[p[0]] = np.array([float(v) for v in p[1:]])
    people = sum(v for k, v in rows.items() if k.startswith("Employment people")) * 1e3
    hours = sum(v for k, v in rows.items() if k.startswith("Employment hours")) * 1e6
    return reg, sec, people, hours


def group(reg, sec, people, hours):
    regions = list(dict.fromkeys(reg))
    first = [s for r, s in zip(reg, sec) if r == regions[0]]
    farm = set(first[:FARM_N])
    out = {}
    for r in regions:
        d = {"farm": [0.0, 0.0], "fish": [0.0, 0.0], "water": [0.0, 0.0], "all": [0.0, 0.0]}
        for i, (rr, s) in enumerate(zip(reg, sec)):
            if rr != r:
                continue
            k = "farm" if s in farm else "fish" if s == FISH else "water" if s == WATER else None
            for kk in ([k] if k else []) + ["all"]:
                d[kk][0] += people[i]
                d[kk][1] += hours[i]
        out[r] = d
    return out, first[:FARM_N]


def hpp(v):
    return v[1] / v[0] if v[0] > 0 else float("nan")


def main():
    reg, sec, people, hours = load()
    g, farm_names = group(reg, sec, people, hours)
    print("farm products:", farm_names)
    print(f"\n{'region':<7}{'farm p(k)':>11}{'farm h/p':>9}{'fish p(k)':>11}{'fish h/p':>9}{'water p(k)':>12}{'water h/p':>10}{'all h/p':>8}  flags")
    flags = []
    for r, d in g.items():
        fl = []
        for k in ("farm", "fish", "water"):
            v = hpp(d[k])
            if d[k][0] <= 0:
                fl.append(k + ":NO-PERSONS")
            elif v < 1000 or v > 3000:
                fl.append(k + (":LOW" if v < 1000 else ":HIGH"))
                flags.append((r, k, v))
        print(f"{r:<7}{d['farm'][0]/1e3:11.1f}{hpp(d['farm']):9.0f}{d['fish'][0]/1e3:11.1f}{hpp(d['fish']):9.0f}"
              f"{d['water'][0]/1e3:12.1f}{hpp(d['water']):10.0f}{hpp(d['all']):8.0f}  {' '.join(fl)}")
    world = {k: [sum(g[r][k][0] for r in g), sum(g[r][k][1] for r in g)] for k in ("farm", "fish", "water", "all")}
    eu = {k: [sum(g[r][k][0] for r in EU27), sum(g[r][k][1] for r in EU27)] for k in ("farm", "fish", "water")}
    print("\nWORLD (persons M, hours bn, h/p):", {k: (round(v[0] / 1e6, 2), round(v[1] / 1e9, 2), round(hpp(v))) for k, v in world.items()})
    print("EU27  (persons k, hours M, h/p):", {k: (round(v[0] / 1e3, 1), round(v[1] / 1e6, 1), round(hpp(v))) for k, v in eu.items()})
    us = g["US"]["farm"]
    print("\nAgainst the national counts:")
    print(f"US farm persons {us[0]:,.0f} vs {NAT['US_farm']:,.0f} (ratio {us[0]/NAT['US_farm']:.2f}); hours {us[1]/1e9:.3f} bn; h/p {hpp(us):.0f}; hours at national count {us[1]/NAT['US_farm']:.0f}")
    print(f"World fishing persons {world['fish'][0]:,.0f} vs {NAT['world_fish']:,.0f} (ratio {world['fish'][0]/NAT['world_fish']:.2f}); h/p {hpp(world['fish']):.0f}")
    print(f"EU27 water persons {eu['water'][0]:,.0f} vs {NAT['EU_water']:,.0f} (ratio {eu['water'][0]/NAT['EU_water']:.2f}); h/p {hpp(eu['water']):.0f}")
    nfarm = sum(1 for f in flags if f[1] == "farm")
    print(f"\nregions with farm h/p outside 1000-3000: {nfarm} of {len(g)}")
    json.dump({"regions": g, "world": world, "eu27": eu, "flags": flags}, open(os.path.join(HERE, "rows_result.json"), "w"), indent=1)
    print("\nDECLARED OUTCOMES")
    de, jp = hpp(g["DE"]["farm"]), hpp(g["JP"]["farm"])
    res = {
        "D1 US farm h/p < 600": hpp(us) < 600,
        "D2 US farm persons within 2.03-3.39M": 2.03e6 <= us[0] <= 3.39e6,
        "D3 world fish persons within 30.9-92.7M": 30.9e6 <= world["fish"][0] <= 92.7e6,
        "D4 EU27 water persons < 203,600": eu["water"][0] < 203600,
        "D5 >=10 regions farm h/p outside band": nfarm >= 10,
        "D6 DE and JP farm h/p inside band": 1000 <= de <= 3000 and 1000 <= jp <= 3000,
    }
    for k, v in res.items():
        print(("HELD   " if v else "FAILED ") + k)


def run_tests():
    reg, sec, people, hours = load()
    g, names = group(reg, sec, people, hours)
    bad = 0

    def chk(name, cond, msg=""):
        nonlocal bad
        ok = bool(cond)
        bad += (not ok)
        print("pass" if ok else "FAIL", name, "" if ok else msg)
    chk("T1 49 regions", len(g) == 49, len(g))
    chk("T2 world hours 2.5 to 8 trillion", 2.5e12 <= sum(d["all"][1] for d in g.values()) <= 8e12)
    chk("T3 fish row name exists", FISH in sec)
    chk("T4 water row name exists", WATER in sec)
    chk("T5 US all-sector h/p in 1000..2500", 1000 <= hpp(g["US"]["all"]) <= 2500, hpp(g["US"]["all"]))
    chk("T6 farm group has 15 names, first is rice, last is wool", len(names) == 15 and names[0] == "Paddy rice" and names[-1].startswith("Wool"), names)
    chk("T7 world persons 2 to 5 billion", 2e9 <= sum(d["all"][0] for d in g.values()) <= 5e9)
    return bad


if __name__ == "__main__":
    if "--test" in sys.argv:
        raise SystemExit(1 if run_tests() else 0)
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        main()
    print(buf.getvalue())
    open(os.path.join(HERE, "ROWS_RUN.txt"), "w", encoding="utf-8").write(buf.getvalue())
