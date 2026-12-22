#!/usr/bin/env python3
"""
fruit_veg_supply.py -- fruit and vegetables at the shop, and how much of its own
food an area grows, 2022.

Source: FAOSTAT Food Balances, read straight from the bulk file
06-simulation/data/fao/FoodBalanceSheets_E_All_Data_Normalized.zip, rows for 2022.
Standard library only; run with python -I, because the input is a downloaded file.
The script only reads the data folder. It writes nothing there.

Prints:
 1. Vegetables (FAO item group 2918) and fruit (group 2919, "Fruits - Excluding Wine"),
    grams a person a day at the shop: element 645 (kg a person a year) x 1000 / 365.
 2. The European Union (27) against the US: vegetables and fruit in grams; sugar and
    sweeteners (2909), vegetable oils (2914) and all food (2901, "Grand Total") in
    kilocalories a person a day (element 664).
 3. Production / domestic supply, in tonnes (elements 5511 / 5301), for vegetables,
    fruit and oil crops (2913).
 4. Which items are in the fruit group, and whether juice is in it.

Declared before the run in DECLARED.md (2026-12-22, later).

Run:  python -I fruit_veg_supply.py           # tables and declared outcomes FV1 to FV7
      python -I fruit_veg_supply.py --test    # self-tests T1 to T7
"""
import csv
import io
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from food_balance import GROUPS, GROUP_OF   # noqa: E402  (leaf item codes of each FAO group)

ZIP = os.path.join(SIM, "data", "fao", "FoodBalanceSheets_E_All_Data_Normalized.zip")
MEMBER = "FoodBalanceSheets_E_All_Data_(Normalized).csv"
ITEM_LIST = "FoodBalanceSheets_E_ItemCodes.csv"
CUT = os.path.join(SIM, "data", "fao", "fbs_2022.csv")   # the cut copy the other scripts read (test T7)
YEAR = "2022"
DAYS = 365

# FAO area code: name printed
AREAS = {"5000": "World", "5100": "Africa", "5101": "Eastern Africa", "5303": "Southern Asia",
         "5707": "European Union (27)", "231": "United States of America", "79": "Germany",
         "351": "China", "41": "China, mainland", "100": "India", "21": "Brazil"}
PART1 = ["5000", "5100", "5101", "5303", "5707", "231", "79", "351", "41", "100"]
PART3 = ["5707", "231", "79", "5000"]

# FAO group items (codes 29xx) and the leaf items inside them (from food_balance.py)
VEG, FRUIT, OILCROPS = 2918, 2919, 2913
SUGAR, VEG_OILS, TOTAL = 2909, 2914, 2901
PLANT_PRODUCTS, ANIMAL_PRODUCTS = 2903, 2941
LEAVES = {VEG: sorted(GROUPS["Vegetables"]), FRUIT: sorted(GROUPS["Fruits"]),
          OILCROPS: sorted(GROUPS["Oilcrops"])}
ORANGES, APPLES = 2611, 2617

POP, KG_YEAR, KCAL_DAY = "511", "645", "664"
PROD, IMP, EXP, STOCK, SUPPLY, FOOD = "5511", "5611", "5911", "5072", "5301", "5142"

# the earlier helper's figures (DECLARED.md, FV3)
EARLIER = {
    ("grams, fruit and vegetables", "5000"): 643, ("grams, fruit and vegetables", "5100"): 369,
    ("grams, fruit and vegetables", "5101"): 282, ("grams, fruit and vegetables", "5303"): 385,
    ("grams, vegetables", "5707"): 376, ("grams, vegetables", "231"): 350,
    ("grams, fruit", "5707"): 290, ("grams, fruit", "231"): 497,
    ("kcal, sugar and sweeteners", "5707"): 397, ("kcal, sugar and sweeteners", "231"): 594,
    ("kcal, vegetable oils", "5707"): 517, ("kcal, vegetable oils", "231"): 763,
    ("kcal, all food", "5707"): 3555, ("kcal, all food", "231"): 3930,
    ("ratio, vegetables", "5707"): 0.85, ("ratio, fruit", "5707"): 0.80, ("ratio, oil crops", "5707"): 0.63,
    ("ratio, vegetables", "231"): 0.68, ("ratio, fruit", "231"): 0.29, ("ratio, oil crops", "231"): 1.69,
    ("ratio, vegetables", "79"): 0.21, ("ratio, fruit", "79"): 0.29,
}


# ---------------------------------------------------------------- input
def load(path=ZIP):
    """data[area][item][element] = value, for the 2022 rows of the areas in AREAS"""
    z = zipfile.ZipFile(path)
    rd = csv.reader(io.TextIOWrapper(z.open(MEMBER), encoding="latin-1"))
    col = {h: i for i, h in enumerate(next(rd))}
    ya, aa, ia, na, ea, va = (col[k] for k in ("Year", "Area Code", "Item Code", "Item", "Element Code", "Value"))
    data, names, nrows = {}, {}, 0
    for row in rd:
        if row[ya] != YEAR or row[aa] not in AREAS:
            continue
        try:
            v = float(row[va])
        except ValueError:
            continue
        it = int(row[ia])
        data.setdefault(row[aa], {}).setdefault(it, {})[row[ea]] = v
        names[it] = row[na]
        nrows += 1
    items = [r for r in csv.reader(io.TextIOWrapper(z.open(ITEM_LIST), encoding="latin-1"))][1:]
    return data, names, items, nrows


def get(data, a, it, el):
    return data.get(a, {}).get(it, {}).get(el)


def grams(kg_year):
    return kg_year * 1000 / DAYS


# ---------------------------------------------------------------- figures
def figures(data):
    f = {}
    for a in AREAS:
        v = grams(get(data, a, VEG, KG_YEAR) or 0.0)
        fr = grams(get(data, a, FRUIT, KG_YEAR) or 0.0)
        f[("grams, vegetables", a)] = v
        f[("grams, fruit", a)] = fr
        f[("grams, fruit and vegetables", a)] = v + fr
        for key, it in (("kcal, sugar and sweeteners", SUGAR), ("kcal, vegetable oils", VEG_OILS),
                        ("kcal, all food", TOTAL)):
            f[(key, a)] = get(data, a, it, KCAL_DAY)
        for key, it in (("ratio, vegetables", VEG), ("ratio, fruit", FRUIT), ("ratio, oil crops", OILCROPS)):
            p, s = get(data, a, it, PROD), get(data, a, it, SUPPLY)
            f[(key, a)] = p / s if p is not None and s else None
    return f


def balance_gap(data, a, it):
    """(production + imports - exports - stock added - domestic supply) / domestic supply"""
    g = lambda el: get(data, a, it, el) or 0.0
    s = g(SUPPLY)
    return (g(PROD) + g(IMP) - g(EXP) - g(STOCK) - s) / s if s else None


# ---------------------------------------------------------------- print
def show(data, names, items, nrows):
    f = figures(data)
    print(f"FAO food balance sheets, {YEAR}, read from {os.path.basename(ZIP)}: {nrows:,} rows for {len(AREAS)} areas.")
    print(f"Vegetables = item group {VEG} ({names[VEG]}): items "
          + ", ".join(f"{i} {names[i]}" for i in LEAVES[VEG] if i in names) + ".")
    print(f"Fruit = item group {FRUIT} ({names[FRUIT]}): items "
          + ", ".join(f"{i} {names[i]}" for i in LEAVES[FRUIT] if i in names) + ".")
    print(f"Grams a person a day = element {KG_YEAR} (kg a person a year) x 1000 / {DAYS}.")

    print("\n1. FRUIT AND VEGETABLES AT THE SHOP (FAO food supply), grams a person a day")
    print(f"  {'area':<28}{'people, m':>11}{'vegetables':>12}{'fruit':>8}{'sum':>8}{'sum from food t':>17}")
    for a in PART1:
        p = get(data, a, 2501, POP) * 1000
        ft = sum(get(data, a, it, FOOD) or 0.0 for it in (VEG, FRUIT)) * 1e9 / p / DAYS
        print(f"  {AREAS[a]:<28}{p / 1e6:11.1f}{f[('grams, vegetables', a)]:12.0f}{f[('grams, fruit', a)]:8.0f}"
              f"{f[('grams, fruit and vegetables', a)]:8.0f}{ft:17.0f}")
    print("  'sum from food t' = food tonnes (element 5142) / population / 365, a check on element 645.")
    print("  'China' (351) is the mainland with Hong Kong, Macao and Taiwan.")
    w = data["5000"]
    print(f"  Worked example, world: vegetables {w[VEG][KG_YEAR]:.2f} kg a year = {w[VEG][KG_YEAR]:.2f} x 1000 / 365 = "
          f"{grams(w[VEG][KG_YEAR]):.1f} g a day; fruit {w[FRUIT][KG_YEAR]:.2f} kg = {grams(w[FRUIT][KG_YEAR]):.1f} g; "
          f"sum {f[('grams, fruit and vegetables', '5000')]:.1f} g.")

    print("\n2. EUROPEAN UNION (27) AGAINST THE UNITED STATES, a person a day")
    print(f"  {'':<34}{'EU-27':>9}{'US':>9}{'US - EU':>9}{'US / EU':>9}")
    for key, unit in (("grams, vegetables", "g"), ("grams, fruit", "g"), ("grams, fruit and vegetables", "g"),
                      ("kcal, sugar and sweeteners", "kcal"), ("kcal, vegetable oils", "kcal"),
                      ("kcal, all food", "kcal")):
        e, u = f[(key, "5707")], f[(key, "231")]
        print(f"  {key.split(', ', 1)[1] + ' (' + unit + ')':<34}{e:9.0f}{u:9.0f}{u - e:9.0f}{u / e:9.2f}")
    print(f"  kcal items: {SUGAR} {names[SUGAR]}; {VEG_OILS} {names[VEG_OILS]}; {TOTAL} {names[TOTAL]} (element {KCAL_DAY}).")

    print("\n3. PRODUCTION / DOMESTIC SUPPLY, tonnes (below 1: the area uses more than it grows)")
    print(f"  {'area':<28}{'vegetables':>12}{'fruit':>8}{'oil crops':>11}")
    for a in PART3:
        print(f"  {AREAS[a]:<28}" + "".join(f"{f[(k, a)]:{wd}.2f}" for k, wd in
                                            (("ratio, vegetables", 12), ("ratio, fruit", 8), ("ratio, oil crops", 11))))
    print("  The world is printed as a check: its trade nets out, so its ratios should be near 1.")
    print(f"\n  The balance behind each ratio, million tonnes (oil crops = item group {OILCROPS}, {names[OILCROPS]})")
    print(f"  {'area':<26}{'group':<12}{'grown':>8}{'in':>8}{'out':>8}{'stock+':>8}{'used':>8}{'ratio':>7}")
    for a in PART3[:3]:
        for it, gname in ((VEG, "vegetables"), (FRUIT, "fruit"), (OILCROPS, "oil crops")):
            g = lambda el: (get(data, a, it, el) or 0.0) / 1000
            print(f"  {AREAS[a]:<26}{gname:<12}{g(PROD):8.1f}{g(IMP):8.1f}{g(EXP):8.1f}{g(STOCK):8.1f}{g(SUPPLY):8.1f}"
                  f"{g(PROD) / g(SUPPLY):7.2f}")
    print("  Example, Germany's vegetables: "
          f"{get(data, '79', VEG, PROD) / 1000:.1f} grown / {get(data, '79', VEG, SUPPLY) / 1000:.1f} used = "
          f"{f[('ratio, vegetables', '79')]:.2f}.")
    print("\n  Germany's vegetables by item (printed for detail; not declared), thousand tonnes")
    print(f"  {'item':<26}{'grown':>8}{'in':>8}{'out':>8}{'used':>8}{'g a day':>9}")
    for it in LEAVES[VEG]:
        if it not in data["79"]:
            continue
        g = lambda el: get(data, "79", it, el) or 0.0
        print(f"  {names[it]:<26}{g(PROD):8.0f}{g(IMP):8.0f}{g(EXP):8.0f}{g(SUPPLY):8.0f}{grams(g(KG_YEAR)):9.0f}")

    print("\n4. WHAT IS IN THE FRUIT GROUP, AND JUICE")
    print(f"  {'item':<34}{'US g a day':>11}{'US share':>10}{'EU-27 g a day':>15}")
    us_tot = sum(get(data, "231", it, KG_YEAR) or 0.0 for it in LEAVES[FRUIT])
    for it in LEAVES[FRUIT]:
        if it not in data["231"] and it not in data["5707"]:
            continue
        u = get(data, "231", it, KG_YEAR) or 0.0
        e = get(data, "5707", it, KG_YEAR) or 0.0
        print(f"  {str(it) + ' ' + names[it]:<34}{grams(u):11.0f}{100 * u / us_tot:9.1f}%{grams(e):15.0f}")
    juice = [r[2] for r in items if "juice" in r[2].lower()]
    print(f"  Items in the FAO item list of the food balance sheets: {len(items)}. Names that contain 'juice': {juice or 'none'}.")
    b = lambda el: (get(data, "21", ORANGES, el) or 0.0) / 1000
    print(f"  Brazil, 'Oranges, Mandarines', million tonnes: grown {b(PROD):.1f}, sent abroad {b(EXP):.1f}, used at home {b(SUPPLY):.1f}.")
    u = lambda el: (get(data, "231", ORANGES, el) or 0.0) / 1000
    print(f"  United States, 'Oranges, Mandarines', million tonnes: grown {u(PROD):.1f}, brought in {u(IMP):.1f}, "
          f"sent abroad {u(EXP):.1f}, used {u(SUPPLY):.1f}; at the shop {grams(get(data, '231', ORANGES, KG_YEAR)):.0f} g a day.")
    outcomes(data, names, items, f)


def outcomes(data, names, items, f):
    res = []

    def chk(name, ok, msg):
        res.append((name, ok, msg))
    w = f[("grams, fruit and vegetables", "5000")]
    chk("FV1", 600 <= w <= 700, f"world {w:.1f} g")
    low3 = {a: f[("grams, fruit and vegetables", a)] for a in ("5100", "5101", "5303")}
    lowest = min(PART1, key=lambda a: f[("grams, fruit and vegetables", a)])
    chk("FV2", all(v < 400 for v in low3.values()) and lowest == "5101",
        ", ".join(f"{AREAS[a]} {v:.0f} g" for a, v in low3.items()) + f"; lowest: {AREAS[lowest]}")
    off = []
    for k, e in EARLIER.items():
        v = f[k]
        tol = 0.01 if k[0].startswith("ratio") else 1.0
        if v is None or abs(v - e) > tol + 1e-9:
            off.append(f"{k[0]} {AREAS[k[1]]}: {v} against {e}")
    chk("FV3", not off, f"{len(EARLIER) - len(off)} of {len(EARLIER)} come back" + (f"; off: {off}" if off else ""))
    bx = (get(data, "21", ORANGES, EXP) or 0.0) / 1000
    chk("FV4", bx > 3.0, f"Brazil 'Oranges, Mandarines' exports {bx:.2f} million t")
    juice = [r[2] for r in items if "juice" in r[2].lower()]
    chk("FV5", not juice, f"{len(items)} items; names with 'juice': {juice or 'none'}")
    tot = sum(get(data, "231", it, KG_YEAR) or 0.0 for it in LEAVES[FRUIT])
    sh = ((get(data, "231", ORANGES, KG_YEAR) or 0.0) + (get(data, "231", APPLES, KG_YEAR) or 0.0)) / tot
    chk("FV6", 0.25 <= sh <= 0.60, f"US oranges and apples {100 * sh:.1f}% of fruit by weight")
    gaps = [(AREAS[a], names[it], balance_gap(data, a, it)) for a in PART1 for it in (VEG, FRUIT, OILCROPS)]
    worst = max(gaps, key=lambda x: abs(x[2]))
    chk("FV7", abs(worst[2]) <= 0.01, f"largest gap {100 * worst[2]:+.2f}% ({worst[0]}, {worst[1]})")
    print("\nDECLARED OUTCOMES (DECLARED.md, 2026-12-22, later)")
    for name, ok, msg in res:
        print(f"  {name}: {'HELD' if ok else 'FAILED'}: {msg}")
    return res


# ---------------------------------------------------------------- self-tests
def test(data, names, items):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    worst = 0.0
    for a in AREAS:
        for g in (VEG, FRUIT):
            for el in (KG_YEAR, PROD, SUPPLY):
                tot = get(data, a, g, el)
                s = sum(get(data, a, it, el) or 0.0 for it in LEAVES[g])
                if tot:
                    worst = max(worst, abs(s - tot) / tot)
    chk("T1", worst <= 0.005, f"items add to the vegetable and fruit groups, largest gap {100 * worst:.3f}%")
    worst = 0.0
    for a in AREAS:
        p = get(data, a, 2501, POP) * 1000
        for g in (VEG, FRUIT):
            a645 = grams(get(data, a, g, KG_YEAR))
            a5142 = get(data, a, g, FOOD) * 1e9 / p / DAYS
            worst = max(worst, abs(a645 - a5142) / a645)
    chk("T2", worst <= 0.01, f"grams from element 645 against food tonnes / population, largest gap {100 * worst:.3f}%")
    msg, ok = [], True
    for a in ("5000", "5707", "231"):
        s = sum(e.get(KCAL_DAY, 0.0) for it, e in data[a].items() if it in GROUP_OF)
        t = data[a][TOTAL][KCAL_DAY]
        ok &= abs(s - t) / t <= 0.01
        msg.append(f"{AREAS[a]} {s:.0f} against {t:.0f}")
    chk("T3", ok, "kcal of the single items against the Grand Total: " + "; ".join(msg))
    worst = 0.0
    for a in AREAS:
        t = data[a][TOTAL][KCAL_DAY]
        s = data[a][PLANT_PRODUCTS][KCAL_DAY] + data[a][ANIMAL_PRODUCTS][KCAL_DAY]
        worst = max(worst, abs(s - t) / t)
    chk("T4", worst <= 0.01, f"plant + animal products against the Grand Total, largest gap {100 * worst:.3f}%")
    gaps = [abs(balance_gap(data, a, it)) for a in AREAS for it in (VEG, FRUIT, OILCROPS)]
    chk("T5", max(gaps) <= 0.01, f"grown + in - out - stock added = used, largest gap {100 * max(gaps):.3f}%")
    chk("T6", abs(grams(36.5) - 100.0) < 1e-9, f"36.5 kg a year = {grams(36.5):.6f} g a day (100 by hand)")
    if os.path.exists(CUT):
        n = diff = 0
        seen = set()
        for row in csv.DictReader(open(CUT, encoding="utf-8")):
            if row["area_code"] not in AREAS:
                continue
            try:
                v = float(row["value"])
            except ValueError:
                continue
            it, el = int(row["item_code"]), row["element_code"]
            n += 1
            seen.add((row["area_code"], it, el))
            if get(data, row["area_code"], it, el) != v:
                diff += 1
        mine = sum(len(e) for a in data.values() for e in a.values())
        chk("T7", diff == 0 and n == mine, f"{n:,} rows of fbs_2022.csv, {mine:,} read from the bulk file, {diff} differ")
    else:
        print("skip T7: fbs_2022.csv is not on this computer")
    return bad


if __name__ == "__main__":
    d, nm, il, nr = load()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(d, nm, il) else 0)
    show(d, nm, il, nr)
