#!/usr/bin/env python3
"""
food_groups.py -- hours by food group, 2022, with the hours with paid leave
taken out (world_hours_pwt_result.json).

1. Hours for each million kilocalories and each kilogram, by crop group, where
   the crop is grown: the table's crop hours with suppliers over the FAO tonnes
   grown. The table has ONE product for roots, pulses, nuts, vegetables and
   fruit; two conventions split it (K: by kilocalories, T: by tonnes).
2. A range for the hours behind food above the need, where the food is bought:
   today's convention (the mix of all food), cheapest calories first, and
   costliest first.
3. Hunger inside a region: the reserve identity, a sweep of a reserve R, and
   a log-normal model of how food is spread.
4. 400 g of fruit and vegetables a day: hours a person a year.

Declared before the run in DECLARED.md (2026-12-22). Standard library only;
run with python -I, because the FAO input is a downloaded file.

Run:  python -I food_groups.py           # tables; writes food_groups_result.json
      python -I food_groups.py --test    # self-tests S0 to S9
"""
import csv
import io
import json
import math
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from food_balance import RAW, GROUP_OF, GROUPS, PRIMARY_CROPS   # noqa: E402
from food_hours_by_line import REGION_OF                        # noqa: E402

FBS = os.path.join(SIM, "data", "fao", "fbs_2022.csv")
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
O = json.load(open(os.path.join(HERE, "world_hours_pwt_result.json")))
LINE = json.load(open(os.path.join(HERE, "food_hours_by_line_pwt_result.json")))
OUT = os.path.join(HERE, "food_groups_result.json")

NEED = 2353            # kcal a person a day (Berners-Lee and others 2018)
MIN_KCAL = 1800        # ASSUMED: a round figure near the FAO minimum dietary energy requirement
FLOOR = 0.025          # share of people allowed below MIN_KCAL in the reserve model
Z_FLOOR = -1.959963985  # standard normal quantile of 0.025
FV_KG_YEAR = 0.400 * 365   # WHO: 400 g of fruit and vegetables a day
US_REPAIR = 3.6        # US farm hours x 3.6, the rough repair of RESULTS.md
RESERVES = [0, 200, 400, 600, 800, 1000]
CVS = [0.20, 0.25, 0.30, 0.35]
HUNGRY_WORLD = 0.082   # WHO and four UN agencies, 2025 (Data_essentials-evidence-tables.md)
HUNGRY_AFRICA = 0.20   # "more than 20%" in Africa, same source; region differs from WF

REGIONS = O["region_list"]
PIDX = {p: i for i, p in enumerate(O["products"])}
EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT",
      "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
SETS = {"World": REGIONS, "United States": ["US"], "European Union (27)": EU, "China": ["CN"],
        "India": ["IN"], "Africa outside South Africa": ["WF"], "Brazil": ["BR"]}

LUMP = "Vegetables, fruit, nuts"
CROP_GROUPS = {   # group: (products of the table, FAO groups)
    "Cereals": (["Paddy rice", "Wheat", "Cereal grains nec"], ["Cereals"]),
    "Roots to fruit (one product)": ([LUMP], ["Starchy roots", "Pulses", "Treenuts", "Vegetables", "Fruits"]),
    "Oil crops": (["Oil seeds"], ["Oilcrops"]),
    "Sugar crops": (["Sugar cane, sugar beet"], ["Sugar crops"]),
}
LUMP_PARTS = {"Roots": ["Starchy roots"], "Pulses and nuts": ["Pulses", "Treenuts"],
              "Vegetables": ["Vegetables"], "Fruit": ["Fruits"]}
MAT = {   # class of the table's material account -> product
    "Rice": "Paddy rice", "Wheat": "Wheat", "Cereals n.e.c.": "Cereal grains nec",
    "Roots and tubers": LUMP, "Pulses": LUMP, "Nuts": LUMP, "Vegetables": LUMP, "Fruits": LUMP,
    "Oil bearing crops": "Oil seeds", "Sugar crops": "Sugar cane, sugar beet"}
FOOD_CROPS = ["Paddy rice", "Wheat", "Cereal grains nec", LUMP, "Oil seeds", "Sugar cane, sugar beet"]

# where the food is bought: (name, product numbers 1-based, first-name fragments, FAO groups)
BUY = [
    ("Cereals", [1, 2, 3, 49], ["Paddy rice", "Wheat", "Cereal grains nec", "Processed rice"], ["Cereals"]),
    ("Roots to fruit", [4], [LUMP], ["Starchy roots", "Pulses", "Treenuts", "Vegetables", "Fruits"]),
    ("Oil crops and oils", [5, 47], ["Oil seeds", "products of Vegetable oils"], ["Oilcrops", "Vegetable oils"]),
    ("Sugar crops and sugar", [6, 50], ["Sugar cane", "Sugar"], ["Sugar crops", "Sugar and sweeteners"]),
    ("Coffee, tea, cocoa, spices", [8], ["Crops nec"], ["Stimulants", "Spices"]),
    ("Meat", [9, 10, 11, 12, 43, 44, 45, 46],
     ["Cattle", "Pigs", "Poultry", "Meat animals nec", "Products of meat cattle", "Products of meat pigs",
      "Products of meat poultry", "Meat products nec"], ["Meat", "Offals", "Animal fats"]),
    ("Eggs, other animal products", [13], ["Animal products nec"], ["Eggs"]),
    ("Milk", [14, 48], ["Raw milk", "Dairy products"], ["Milk"]),
    ("Fish", [19, 53], ["Fish and other fishing", "Fish products"], ["Fish and seafood", "Aquatic plants"]),
    ("Drinks", [52], ["Beverages"], ["Alcoholic beverages"]),
    ("Food products nec", [51], ["Food products nec"], ["Miscellaneous"]),
]
PLANT_POOL = ["Cereals", "Roots to fruit", "Oil crops and oils", "Sugar crops and sugar", "Food products nec"]
GOODS = range(0, 149)
TRADE = [153, 154]           # 0-based: wholesale, retail
VARIANTS = ["main", "51 to cereals", "roots to fruit by tonnes", "51 over all groups"]
# "51 over all groups" was added AFTER the run, and was not declared: the run showed that
# product 51 holds milk and egg hours too (China: raw milk 2.6 billion hours worked, 0.4 bought as milk).


# ---------------------------------------------------------------- inputs
def load_fao():
    d = {k: {} for k in ["prod_t", "prod_k", "food_t", "food_k", "item_prod_t", "item_prod_k"]}
    pop = {}
    no_raw = 0.0

    def add(key, k, v):
        d[key][k] = d[key].get(k, 0.0) + v
    for row in csv.DictReader(open(FBS, encoding="utf-8")):
        a = int(row["area_code"])
        if a >= 5000 or a == 351:
            continue
        r = REGION_OF.get(a)
        if r is None:
            continue
        it, el = int(row["item_code"]), row["element_code"]
        try:
            v = float(row["value"])
        except ValueError:
            continue
        if it == 2501 and el == "511":
            pop[r] = pop.get(r, 0.0) + v * 1000
            continue
        g = GROUP_OF.get(it)
        if g is None:
            continue
        if el == "5511" and g in PRIMARY_CROPS:
            add("prod_t", (r, g), v * 1000)
            if it in RAW:
                add("prod_k", (r, g), v * 1000 * RAW[it] * 1e4)
            else:
                no_raw += v * 1000
        elif el == "5142":
            add("food_t", (r, g), v * 1000)
        elif el == "661":
            add("food_k", (r, g), v * 1e6)
    return d, pop, no_raw


def load_table():
    z = zipfile.ZipFile(ZIP)
    f = io.TextIOWrapper(z.open("material/F.txt"), encoding="utf-8")
    rd = csv.reader(f, delimiter="\t")
    regs = next(rd)[1:]
    secs = next(rd)[1:]
    next(rd)
    mat = {}                       # (region, product) -> tonnes, class filed under its own product
    pre = "Domestic Extraction Used - Primary Crops - "
    for row in rd:
        if not row[0].startswith(pre):
            continue
        cls = row[0][len(pre):]
        if cls not in MAT:
            continue
        prod = MAT[cls]
        for r, s, v in zip(regs, secs, row[1:]):
            if s == prod and v not in ("", "0"):
                mat[(r, prod)] = mat.get((r, prod), 0.0) + float(v) * 1e3
    x = {}
    for row in csv.reader(io.TextIOWrapper(z.open("x.txt"), encoding="utf-8"), delimiter="\t"):
        if row[0] == "region":
            continue
        x[(row[0], row[1])] = float(row[2])
    return mat, x


# ---------------------------------------------------------------- part 1
def crop_hours(regions, products, repair_us=False, farm_only=False):
    key = "worked_by_region" if farm_only else "chain_by_region"
    h = 0.0
    for r in regions:
        for p in products:
            v = O[key][r][PIDX[p]]
            if repair_us and r == "US" and not farm_only:
                v += (US_REPAIR - 1) * O["worked_by_region"][r][PIDX[p]]
            h += v * 1e6
    return h


def fao_sum(d, key, regions, groups):
    return sum(d[key].get((r, g), 0.0) for r in regions for g in groups)


def part1(d, mat):
    res = {}
    for sname, regs in SETS.items():
        for rep in ([False, True] if sname == "United States" else [False]):
            label = sname + (" (farm hours x 3.6)" if rep else "")
            rows = {}
            for g, (prods, fgs) in CROP_GROUPS.items():
                h = crop_hours(regs, prods, rep)
                k = fao_sum(d, "prod_k", regs, fgs)
                t = fao_sum(d, "prod_t", regs, fgs)
                tm = sum(mat.get((r, p), 0.0) for r in regs for p in prods)
                rows[g] = dict(hours=h, kcal=k, tonnes=t, table_tonnes=tm,
                               h_per_Mkcal=h / (k / 1e6) if k else float("nan"),
                               min_per_kg=h * 60 / (t * 1e3) if t else float("nan"))
            L = rows["Roots to fruit (one product)"]
            parts = {}
            for q, fgs in LUMP_PARTS.items():
                k = fao_sum(d, "prod_k", regs, fgs)
                t = fao_sum(d, "prod_t", regs, fgs)
                hk = L["hours"] * k / L["kcal"] if L["kcal"] else 0.0
                ht = L["hours"] * t / L["tonnes"] if L["tonnes"] else 0.0
                parts[q] = dict(kcal=k, tonnes=t, hours_K=hk, hours_T=ht,
                                K_h_per_Mkcal=hk / (k / 1e6) if k else float("nan"),
                                K_min_per_kg=hk * 60 / (t * 1e3) if t else float("nan"),
                                T_h_per_Mkcal=ht / (k / 1e6) if k else float("nan"),
                                T_min_per_kg=ht * 60 / (t * 1e3) if t else float("nan"))
            res[label] = dict(groups=rows, lump_parts=parts)
    return res


def value_split(d, x):
    """NOT DECLARED; added after the run. Each region's crop hours (six food crop products,
    with suppliers) split between the products by euros of output, then grouped."""
    res = {}
    for sname, regs in SETS.items():
        hv = {g: 0.0 for g in CROP_GROUPS}
        for r in regs:
            H = sum(O["chain_by_region"][r][PIDX[p]] for p in FOOD_CROPS) * 1e6
            X = sum(x.get((r, p), 0.0) for p in FOOD_CROPS)
            for g, (prods, _) in CROP_GROUPS.items():
                hv[g] += H * sum(x.get((r, p), 0.0) for p in prods) / X if X > 0 else 0.0
        rates = {g: hv[g] / (fao_sum(d, "prod_k", regs, fgs) / 1e6) for g, (_, fgs) in CROP_GROUPS.items()}
        res[sname] = dict(hours=hv, h_per_Mkcal=rates)
    return res


def split_diagnostic(x):
    """hours worked on the farm (no suppliers) for each 1,000 euro of output"""
    out = {}
    for sname in ["United States", "China", "India", "Africa outside South Africa", "Brazil", "Germany", "France",
                  "Spain", "Italy", "Indonesia"]:
        r = {"Germany": "DE", "France": "FR", "Spain": "ES", "Italy": "IT", "Indonesia": "ID"}.get(sname) or SETS[sname][0]
        cells = {}
        for p in FOOD_CROPS:
            eur = x.get((r, p), 0.0)                       # million EUR
            h = O["worked_by_region"][r][PIDX[p]]          # million hours
            cells[p] = h / eur * 1e3 if eur > 0 else None
        vals = sorted(v for v in cells.values() if v is not None)
        med = vals[len(vals) // 2] if vals else 0.0
        out[sname] = {p: dict(h_per_kEUR=v, suspect=(v is not None and v < med / 5)) for p, v in cells.items()}
    return out


# ---------------------------------------------------------------- part 2
def buyer_groups(d, pop):
    out = {}
    for r in REGIONS:
        b = O["bought_by_buyer_region"][r]
        e = O["final_demand_eur_by_buyer_region"][r]
        ge = sum(e[i] for i in GOODS)
        th = sum(b[i] for i in TRADE)
        gs = {}
        for name, prods, _, fgs in BUY:
            h = (sum(b[p - 1] for p in prods) + th * sum(e[p - 1] for p in prods) / ge) * 1e6 if ge > 0 else 0.0
            gs[name] = dict(h=h, k=fao_sum(d, "food_k", [r], fgs), t=fao_sum(d, "food_t", [r], fgs))
        parts = {q: dict(k=fao_sum(d, "food_k", [r], f), t=fao_sum(d, "food_t", [r], f))
                 for q, f in LUMP_PARTS.items()}
        out[r] = dict(groups=gs, lump_parts=parts, pop=pop.get(r, 0.0))
    return out


def variant_groups(bg, variant):
    """list of (name, hours, kcal) for one region under one convention"""
    gs = {k: dict(v) for k, v in bg["groups"].items()}
    h51 = gs["Food products nec"]["h"]
    if variant == "51 to cereals":
        gs["Cereals"]["h"] += h51
        gs["Cereals"]["k"] += gs["Food products nec"]["k"]
        del gs["Food products nec"]
    else:
        pool = list(gs) if variant == "51 over all groups" else PLANT_POOL
        K = sum(gs[g]["k"] for g in pool)
        gs["Food products nec"]["h"] = 0.0
        for g in pool:
            gs[g]["h"] += h51 * gs[g]["k"] / K if K > 0 else 0.0
    if variant == "roots to fruit by tonnes":
        L = gs.pop("Roots to fruit")
        T = sum(p["t"] for p in bg["lump_parts"].values())
        for q, p in bg["lump_parts"].items():
            gs["Roots to fruit: " + q] = dict(h=L["h"] * p["t"] / T if T > 0 else 0.0, k=p["k"], t=p["t"])
    return [(n, v["h"], v["k"]) for n, v in gs.items()]


def fill(groups, kcal_above, costliest=False):
    items = sorted([(h / k, h, k, n) for n, h, k in groups if k > 0], reverse=costliest)
    left, hours, used = kcal_above, 0.0, []
    for rate, h, k, n in items:
        if left <= 0:
            break
        take = min(k, left)
        hours += rate * take
        left -= take
        used.append((n, take / k))
    return hours, used


def part2(bgs):
    res = {}
    for r, bg in bgs.items():
        K = sum(g["k"] for g in bg["groups"].values())
        H = sum(g["h"] for g in bg["groups"].values())
        sup = K / bg["pop"] / 365 if bg["pop"] else 0.0
        row = dict(supply=sup, kcal=K, hours=H, reserve={})
        for R in RESERVES:
            a = max(0.0, sup - NEED - R) / sup if sup > 0 else 0.0
            v = dict(share_above=a, today=H * a)
            for var in VARIANTS:
                gl = variant_groups(bg, var)
                v["cheapest " + var], used = fill(gl, a * K)
                v["costliest " + var], _ = fill(gl, a * K, costliest=True)
                if var in ("main", "51 over all groups") and R == 0:
                    row["cheapest_used" + ("" if var == "main" else " 51all")] = used
            row["reserve"][R] = v
        row["rates_main"] = {n: (h / (k / 1e6) if k > 0 else None) for n, h, k in variant_groups(bg, "main")}
        row["hours_main"] = {n: h for n, h, k in variant_groups(bg, "main")}
        row["kcal_main"] = {n: k for n, h, k in variant_groups(bg, "main")}
        res[r] = row
    return res


def set_sum(p2, regs, R, key):
    return sum(p2[r]["reserve"][R][key] for r in regs)


# ---------------------------------------------------------------- part 3
def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def sig(cv):
    return math.sqrt(math.log(1 + cv * cv))


def share_below(x, mean, cv):
    s = sig(cv)
    return phi((math.log(x / mean) + s * s / 2) / s)


def supply_for_floor(cv, minimum=MIN_KCAL):
    s = sig(cv)
    return minimum / math.exp(-s * s / 2 + Z_FLOOR * s)


def calibrate(mean, share, minimum=MIN_KCAL):
    lo, hi = 0.01, 2.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if share_below(minimum, mean, mid) < share:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def partial_moments(mean, cv, need=NEED, step=0.0005):
    """numeric: E[(X-need)+], E[(need-X)+] for log-normal X (trapezoid in z)"""
    s = sig(cv)
    mu = math.log(mean) - s * s / 2
    above = below = 0.0
    n = int(16 / step)
    for i in range(n + 1):
        z = -8 + i * step
        w = (0.5 if i in (0, n) else 1.0) * step * math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
        xv = math.exp(mu + s * z)
        if xv > need:
            above += w * (xv - need)
        else:
            below += w * (need - xv)
    return above, below


def part3(p2):
    res = dict(identity=[], floor_supply={}, calibration={}, regions={})
    for m in [2400, 2612, 3003, 3473, 3930]:
        for cv in CVS:
            a, b = partial_moments(m, cv)
            res["identity"].append(dict(mean=m, cv=cv, above=a, below=b, net=a - b, mean_minus_need=m - NEED))
    for cv in CVS:
        M = supply_for_floor(cv)
        res["floor_supply"][cv] = dict(supply=M, reserve=M - NEED)
    wsup = sum(p2[r]["kcal"] for r in REGIONS) / sum(LINE["above"][r]["population"] for r in REGIONS) / 365
    res["calibration"]["world"] = dict(supply=wsup, share=HUNGRY_WORLD, cv=calibrate(wsup, HUNGRY_WORLD))
    res["calibration"]["Africa outside South Africa"] = dict(
        supply=p2["WF"]["supply"], share=HUNGRY_AFRICA, cv=calibrate(p2["WF"]["supply"], HUNGRY_AFRICA))
    for sname, regs in SETS.items():
        K = sum(p2[r]["kcal"] for r in regs)
        P = sum(LINE["above"][r]["population"] for r in regs)
        sup = K / P / 365
        res["regions"][sname] = dict(supply=sup, below_min_cv30=share_below(MIN_KCAL, sup, 0.30),
                                     share_above={R: (set_sum(p2, regs, R, "today") / sum(p2[r]["hours"] for r in regs))
                                                  for R in RESERVES})
    return res


# ---------------------------------------------------------------- part 4
def part4(d, pop):
    res = {}
    for sname, regs in SETS.items():
        for rep in ([False, True] if sname == "United States" else [False]):
            label = sname + (" (farm hours x 3.6)" if rep else "")
            lump = CROP_GROUPS["Roots to fruit (one product)"][1]
            h = crop_hours(regs, [LUMP], rep)
            k = fao_sum(d, "prod_k", regs, lump)
            t = fao_sum(d, "prod_t", regs, lump)
            vk, vt = fao_sum(d, "prod_k", regs, ["Vegetables"]), fao_sum(d, "prod_t", regs, ["Vegetables"])
            fk, ft = fao_sum(d, "prod_k", regs, ["Fruits"]), fao_sum(d, "prod_t", regs, ["Fruits"])
            P = sum(pop.get(r, 0.0) for r in regs)
            sv = fao_sum(d, "food_t", regs, ["Vegetables"])
            sf = fao_sum(d, "food_t", regs, ["Fruits"])
            kg_now = (sv + sf) * 1e3 / P                       # kg a person a year at the shop
            wv = sv / (sv + sf)
            hkg_T = h / (t * 1e3)
            hkg_K_veg = h / k * (vk / (vt * 1e3))
            hkg_K_fruit = h / k * (fk / (ft * 1e3))
            hkg_K = wv * hkg_K_veg + (1 - wv) * hkg_K_fruit
            res[label] = dict(grams_a_day_now=kg_now * 1e3 / 365, veg_share=wv,
                              h_per_kg_T=hkg_T, h_per_kg_K_veg=hkg_K_veg, h_per_kg_K_fruit=hkg_K_fruit,
                              h_per_kg_K=hkg_K,
                              h_400g_T=FV_KG_YEAR * hkg_T, h_400g_K=FV_KG_YEAR * hkg_K,
                              h_now_T=kg_now * hkg_T, h_now_K=kg_now * hkg_K)
    return res


# ---------------------------------------------------------------- run
def run():
    d, pop, no_raw = load_fao()
    mat, x = load_table()
    bgs = buyer_groups(d, pop)
    p2 = part2(bgs)
    out = dict(part1=part1(d, mat), diagnostic=split_diagnostic(x), value_split=value_split(d, x),
               part2=p2, part3=part3(p2),
               part4=part4(d, pop), tonnes_without_raw_energy=no_raw, buyer_groups=bgs)
    return out, d, bgs


def fmt(v, w=9, p=1):
    return f"{'n/a':>{w}}" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:{w}.{p}f}"


def show(o):
    p1, p2, p3, p4 = o["part1"], o["part2"], o["part3"], o["part4"]
    bgs_of = lambda r: o["buyer_groups"][r]
    print("Hours: worked, paid leave taken out, with suppliers (world_hours_pwt_result.json). 2022.")
    print(f"FAO tonnes grown with no energy factor (left out of kcal): {o['tonnes_without_raw_energy'] / 1e6:.2f} million t")

    print("\n1. WHERE THE CROP IS GROWN: hours for each million kcal (h/M kcal) and minutes for each kg (min/kg)")
    print("   check of totals: FAO tonnes grown / the table's tonnes grown")
    for label, v in p1.items():
        print(f"\n{label}")
        print(f"  {'group':<32}{'bn h':>8}{'Mt FAO':>9}{'FAO/tbl':>9}{'h/M kcal':>10}{'min/kg':>9}")
        for g, r in v["groups"].items():
            ratio = r["tonnes"] / r["table_tonnes"] if r["table_tonnes"] else float("nan")
            print(f"  {g:<32}{r['hours'] / 1e9:8.2f}{r['tonnes'] / 1e9 * 1e3:9.1f}{fmt(ratio, 9, 2)}"
                  f"{fmt(r['h_per_Mkcal'], 10, 1)}{fmt(r['min_per_kg'], 9, 2)}")
        c = v["groups"]["Cereals"]["h_per_Mkcal"]
        lmp = v["groups"]["Roots to fruit (one product)"]["h_per_Mkcal"]
        print(f"  roots-to-fruit / cereals, h per M kcal: {lmp / c:.1f}" if c else "  cereals: no hours")
        print(f"  inside the roots-to-fruit product: {'K h/M kcal':>12}{'K min/kg':>10}{'T h/M kcal':>12}{'T min/kg':>10}")
        for q, r in v["lump_parts"].items():
            print(f"    {q:<30}{fmt(r['K_h_per_Mkcal'], 12)}{fmt(r['K_min_per_kg'], 10, 2)}"
                  f"{fmt(r['T_h_per_Mkcal'], 12)}{fmt(r['T_min_per_kg'], 10, 2)}")

    print("\nTHE TABLE'S SPLIT BETWEEN CROPS: farm hours (no suppliers) for each 1,000 euro of output; * = below 1/5 of the region's median")
    print(f"  {'region':<28}" + "".join(f"{p[:12]:>14}" for p in FOOD_CROPS))
    for s, cells in o["diagnostic"].items():
        print(f"  {s:<28}" + "".join(
            f"{'n/a':>14}" if c['h_per_kEUR'] is None else f"{c['h_per_kEUR']:13.1f}{'*' if c['suspect'] else ' '}"
            for c in cells.values()))
    print("\nNOT DECLARED (added after the run): each region's crop hours split between crop products by euros of output")
    print(f"  {'region':<28}{'cereals h/M kcal':>17}{'roots-to-fruit':>16}{'ratio':>7}{'oil crops':>11}{'sugar crops':>13}")
    for s, v in o["value_split"].items():
        q = v["h_per_Mkcal"]
        c, lmp = q["Cereals"], q["Roots to fruit (one product)"]
        print(f"  {s:<28}{c:17.1f}{lmp:16.1f}{lmp / c:7.1f}{q['Oil crops']:11.1f}{q['Sugar crops']:13.1f}")

    print("\n2. WHERE THE FOOD IS BOUGHT: hours behind food bought for each million kcal at the shop, main convention")
    names = list(next(iter(p2.values()))["rates_main"].keys())
    print(f"  {'region':<28}" + "".join(f"{n[:11]:>12}" for n in names))
    for s, regs in SETS.items():
        rates = []
        for n in names:
            h = sum(p2[r]["hours_main"][n] for r in regs)
            k = sum(p2[r]["kcal_main"][n] for r in regs)
            rates.append(h / (k / 1e6) if k > 0 else None)
        print(f"  {s:<28}" + "".join(fmt(x, 12, 0) for x in rates))
    print("\n  HOURS BEHIND FOOD ABOVE THE NEED, billion hours (no reserve)")
    print(f"  {'region':<28}{'supply':>7}{'% above':>8}{'today':>8}{'cheap':>8}{'cheap51c':>9}{'cheapT':>8}{'cheap51all':>11}"
          f"{'costly':>8}{'costly51c':>10}{'costlyT':>8}{'costly51all':>12}")
    for s, regs in SETS.items():
        K = sum(p2[r]["kcal"] for r in regs)
        P = sum(LINE["above"][r]["population"] for r in regs)
        H = sum(p2[r]["hours"] for r in regs)
        g = lambda key: set_sum(p2, regs, 0, key) / 1e9
        print(f"  {s:<28}{K / P / 365:7.0f}{100 * g('today') * 1e9 / H:8.1f}{g('today'):8.1f}{g('cheapest main'):8.1f}"
              f"{g('cheapest 51 to cereals'):9.1f}{g('cheapest roots to fruit by tonnes'):8.1f}{g('cheapest 51 over all groups'):11.1f}"
              f"{g('costliest main'):8.1f}{g('costliest 51 to cereals'):10.1f}{g('costliest roots to fruit by tonnes'):8.1f}"
              f"{g('costliest 51 over all groups'):12.1f}")
    print("  cheap = cheapest calories first (main convention); 51c = product 51 to cereals; T = roots to fruit split by tonnes;")
    print("  51all = product 51 spread over all eleven groups by kcal (NOT DECLARED, added after the run)")
    print("\n  Hours behind food bought for each million kcal, product 51 over all groups (NOT DECLARED)")
    print(f"  {'region':<28}" + "".join(f"{n[:11]:>12}" for n in names if n != "Food products nec"))
    for s, regs in SETS.items():
        hh, kk = {}, {}
        for r in regs:
            for n, h, k in variant_groups(bgs_of(r), "51 over all groups"):
                hh[n] = hh.get(n, 0.0) + h
                kk[n] = kk.get(n, 0.0) + k
        print(f"  {s:<28}" + "".join(fmt(hh[n] / (kk[n] / 1e6) if kk.get(n) else None, 12, 0)
                                       for n in names if n != "Food products nec"))
    print("\n  Which groups fill the food above the need, cheapest first, main convention (share of the group's kcal used):")
    for s in ["China", "India", "Africa outside South Africa", "United States", "Brazil"]:
        r = SETS[s][0]
        print(f"   {s}: " + "; ".join(f"{n} {100 * f:.0f}%" for n, f in p2[r].get("cheapest_used", [])))
    print("   European Union (Germany shown): " + "; ".join(f"{n} {100 * f:.0f}%" for n, f in p2["DE"].get("cheapest_used", [])))
    print("  The same, product 51 over all groups (NOT DECLARED):")
    for s, r in [("China", "CN"), ("India", "IN"), ("Africa outside South Africa", "WF"), ("United States", "US"),
                 ("Brazil", "BR"), ("Germany", "DE")]:
        print(f"   {s}: " + "; ".join(f"{n} {100 * f:.0f}%" for n, f in p2[r].get("cheapest_used 51all", [])))

    print("\n3. HUNGER INSIDE A REGION")
    print("  Identity: food eaten above the need by those above it, minus the shortfall of those below it (kcal a person a day)")
    print(f"  {'supply':>8}{'CV':>6}{'above':>9}{'short':>9}{'net':>9}{'supply-need':>13}")
    for v in p3["identity"]:
        if v["cv"] in (0.20, 0.35):
            print(f"  {v['mean']:8.0f}{v['cv']:6.2f}{v['above']:9.1f}{v['below']:9.1f}{v['net']:9.1f}{v['mean_minus_need']:13.1f}")
    print(f"  Log-normal model: supply at which {100 * FLOOR:.1f}% of people get less than {MIN_KCAL} kcal (assumed minimum)")
    for cv, v in p3["floor_supply"].items():
        print(f"    CV {cv:.2f}: supply {v['supply']:6.0f}; reserve above the need R = {v['reserve']:5.0f}")
    for s, v in p3["calibration"].items():
        print(f"  CV that puts {100 * v['share']:.1f}% below {MIN_KCAL} at a supply of {v['supply']:.0f}: {v['cv']:.3f}  ({s})")
    print("\n  Share of food hours above the need, today's mix, by reserve R (kcal a person a day)")
    print(f"  {'region':<28}{'supply':>7}{'<1800 at CV .30':>16}" + "".join(f"{'R=' + str(R):>8}" for R in RESERVES))
    for s, v in p3["regions"].items():
        print(f"  {s:<28}{v['supply']:7.0f}{100 * v['below_min_cv30']:15.1f}%" + "".join(
            f"{100 * v['share_above'][R]:7.1f}%" for R in RESERVES))
    print("\n  World hours above the need by reserve R, billion")
    print(f"  {'R':>6}{'today':>9}{'cheap':>9}{'cheap51c':>10}{'cheapT':>9}{'cheap51all':>11}{'costly':>9}")
    for R in RESERVES:
        g = lambda key: set_sum(p2, REGIONS, R, key) / 1e9
        print(f"  {R:6d}{g('today'):9.1f}{g('cheapest main'):9.1f}{g('cheapest 51 to cereals'):10.1f}"
              f"{g('cheapest roots to fruit by tonnes'):9.1f}{g('cheapest 51 over all groups'):11.1f}{g('costliest main'):9.1f}")

    print(f"\n4. FRUIT AND VEGETABLES, 400 g A DAY ({FV_KG_YEAR:.0f} kg a year), at the region's hours for each kg of the roots-to-fruit product")
    print(f"  {'region':<40}{'g/day now':>10}{'h/kg T':>8}{'h/kg K':>8}{'400g T':>8}{'400g K':>8}{'now T':>8}{'now K':>8}")
    for s, v in p4.items():
        print(f"  {s:<40}{v['grams_a_day_now']:10.0f}{v['h_per_kg_T']:8.3f}{v['h_per_kg_K']:8.3f}{v['h_400g_T']:8.1f}"
              f"{v['h_400g_K']:8.1f}{v['h_now_T']:8.1f}{v['h_now_K']:8.1f}")
    print("  hours a person a year; T = hours go with tonnes inside the product; K = hours go with kilocalories")
    outcomes(o)


def outcomes(o):
    p1, p2, p3, p4 = o["part1"], o["part2"], o["part3"], o["part4"]
    res = []

    def chk(name, ok, msg):
        res.append((name, ok, msg))
    bad1 = [r for r in REGIONS if abs(p2[r]["hours"] - LINE["above"][r]["food_hours"]) > 1e-3 * max(LINE["above"][r]["food_hours"], 1)]
    bad2 = [r for r in REGIONS if abs(p2[r]["supply"] - LINE["above"][r]["supply"]) > 1e-3 * max(LINE["above"][r]["supply"], 1)]
    chk("FG1", not bad1 and not bad2, f"regions off: hours {bad1}, kcal {bad2}")
    w = set_sum(p2, REGIONS, 0, "today") / 1e9
    chk("FG2", 322.7 <= w <= 323.7, f"{w:.2f} billion")
    g = p1["World"]["groups"]
    rat = {k: v["tonnes"] / v["table_tonnes"] for k, v in g.items()}
    chk("FG3", all(0.9 <= x <= 1.1 for x in rat.values()), ", ".join(f"{k}: {x:.3f}" for k, x in rat.items()))
    c = g["Cereals"]["h_per_Mkcal"]
    chk("FG4", 15 <= c <= 45, f"{c:.1f}")
    lmp = g["Roots to fruit (one product)"]["h_per_Mkcal"]
    chk("FG5", 250 <= lmp <= 500 and 5 <= lmp / c <= 20, f"{lmp:.1f}; ratio {lmp / c:.1f}")
    n = []
    for s in ["United States", "European Union (27)", "China", "India", "Africa outside South Africa", "Brazil"]:
        gg = p1[s]["groups"]
        rr = gg["Roots to fruit (one product)"]["h_per_Mkcal"] / gg["Cereals"]["h_per_Mkcal"]
        n.append((s, rr))
    chk("FG6", sum(rr >= 3 for _, rr in n) >= 5, ", ".join(f"{s} {rr:.1f}" for s, rr in n))
    lo = set_sum(p2, REGIONS, 0, "cheapest main") / 1e9
    chk("FG7", 80 <= lo <= 200, f"{lo:.1f} billion")
    cn = p2["CN"]["reserve"][0]
    chk("FG8", 0.20 <= cn["cheapest main"] / cn["today"] <= 0.60, f"{cn['cheapest main'] / 1e9:.1f} of {cn['today'] / 1e9:.1f} = {100 * cn['cheapest main'] / cn['today']:.0f}%")
    hi = set_sum(p2, REGIONS, 0, "costliest main") / 1e9
    chk("FG9", 450 <= hi <= 900, f"{hi:.1f} billion")
    dev = max(abs(v["net"] - v["mean_minus_need"]) / v["mean"] for v in p3["identity"])
    chk("FG10", dev <= 0.005, f"largest gap {100 * dev:.4f}% of supply")
    r4 = set_sum(p2, REGIONS, 400, "today") / 1e9
    chk("FG11", 100 <= r4 <= 170, f"{r4:.1f} billion")
    r4c = set_sum(p2, REGIONS, 400, "cheapest main") / 1e9
    chk("FG12", 25 <= r4c <= 90, f"{r4c:.1f} billion")
    m = p3["floor_supply"][0.30]["supply"]
    chk("FG13", 3330 <= m <= 3350, f"{m:.0f}")
    i, e, wd = p4["India"], p4["European Union (27)"], p4["World"]
    ok = (25 <= i["h_400g_T"] <= 120 and 25 <= i["h_400g_K"] <= 120 and e["h_400g_T"] < 15 and e["h_400g_K"] < 15
          and 15 <= wd["h_400g_T"] <= 80)
    chk("FG14", ok, f"India T {i['h_400g_T']:.1f}, K {i['h_400g_K']:.1f}; EU T {e['h_400g_T']:.1f}, K {e['h_400g_K']:.1f}; world T {wd['h_400g_T']:.1f}")
    f, wg = p4["Africa outside South Africa"]["grams_a_day_now"], wd["grams_a_day_now"]
    chk("FG15", f < 400 and wg >= 400, f"Africa outside South Africa {f:.0f} g; world {wg:.0f} g")
    print("\nDECLARED OUTCOMES (DECLARED.md, 2026-12-22)")
    for name, ok, msg in res:
        print(f"  {name}: {'HELD' if ok else 'FAILED'}: {msg}")
    return res


def test(o, d, bgs):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    names = O["products"]
    wrong = [(n, p) for n, prods, frags, _ in BUY for p, f in zip(prods, frags) if not names[p - 1].startswith(f)]
    chk("S0", not wrong, f"product names that do not match: {wrong}")
    seen = [g for _, _, _, fgs in BUY for g in fgs]
    chk("S1", sorted(seen) == sorted(GROUPS.keys()), "every FAO group is in exactly one group where food is bought")
    p2 = o["part2"]
    off = max(abs(p2[r]["hours"] - LINE["above"][r]["food_hours"]) / max(LINE["above"][r]["food_hours"], 1) for r in REGIONS)
    chk("S2", off <= 1e-3, f"groups' hours against the saved food hours, largest gap {100 * off:.4f}%")
    offk = max(abs(p2[r]["supply"] - LINE["above"][r]["supply"]) / LINE["above"][r]["supply"] for r in REGIONS)
    chk("S3", offk <= 1e-3, f"groups' kcal against the saved supply, largest gap {100 * offk:.4f}%")
    w = set_sum(p2, REGIONS, 0, "today")
    chk("S4", abs(w - LINE["hours_above_need"]) / LINE["hours_above_need"] <= 1e-3,
        f"today's convention {w / 1e9:.2f} against the saved {LINE['hours_above_need'] / 1e9:.2f}")
    worst = 0
    for r in REGIONS:
        for R in RESERVES:
            v = p2[r]["reserve"][R]
            for var in VARIANTS:
                if not (v["cheapest " + var] <= v["today"] * (1 + 1e-9) + 1 and v["today"] <= v["costliest " + var] * (1 + 1e-9) + 1):
                    worst += 1
    chk("S5", worst == 0, f"cheapest <= today <= costliest in every region, reserve and convention ({worst} breaks)")
    dev = max(abs(v["net"] - v["mean_minus_need"]) / v["mean"] for v in o["part3"]["identity"])
    chk("S6", dev <= 0.005, f"reserve identity, largest gap {100 * dev:.4f}% of supply")
    m = o["part3"]["floor_supply"][0.30]["supply"]
    chk("S7", 3330 <= m <= 3350, f"supply at CV 0.30 for 2.5% below {MIN_KCAL}: {m:.0f} (3,341 by hand)")
    gaps = []
    for label, v in o["part1"].items():
        L = v["groups"]["Roots to fruit (one product)"]
        for key in ("hours_K", "hours_T"):
            s = sum(p[key] for p in v["lump_parts"].values())
            gaps.append(abs(s - L["hours"]) / max(L["hours"], 1))
    chk("S8", max(gaps) <= 1e-6, f"the parts of the roots-to-fruit product add back to it under K and T ({max(gaps):.1e})")
    # a made-up region: group a 10 h for 100 kcal, group b 100 h for 100 kcal, 150 kcal above the need
    lo, _ = fill([("a", 10.0, 100.0), ("b", 100.0, 100.0)], 150.0)
    hi, _ = fill([("a", 10.0, 100.0), ("b", 100.0, 100.0)], 150.0, costliest=True)
    chk("S9", abs(lo - 60.0) < 1e-9 and abs(hi - 105.0) < 1e-9, f"made-up region: cheapest {lo} (60 by hand), costliest {hi} (105 by hand)")
    return bad


if __name__ == "__main__":
    o, d, bgs = run()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o, d, bgs) else 0)
    show(o)
    json.dump(o, open(OUT, "w"), indent=1, default=str)
