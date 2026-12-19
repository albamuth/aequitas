"""Figures for one person and one day.

This script measures nothing new. It reads the saved results of the other
runs in this folder and divides them by people and by the 365 days of a year.
It also converts a few published totals (water, energy, materials) to one
person and one day. Every published total is a named constant below.

Reads:  hours_by_buyer_pwt_groups.json     (hours behind what one person gets, paid leave taken out)
        world_hours_pwt_result.json        (hours worked, paid leave taken out)
        unpaid_work_pwt_result.json        (unpaid hours, adults, and paid hours with paid leave taken out)
        food_hours_by_line_pwt_result.json (crop hours on each line of the food balance)

Run:    python per_person_per_day.py           prints the tables
        python per_person_per_day.py --test    arithmetic checks only
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DAYS = 365

ESSENTIALS = ["Food", "Buildings and construction", "Transport", "Education",
              "Health and social work", "Hotels and restaurants", "Clothing",
              "Materials", "Energy", "Water and sanitation"]
OTHER = ["Public administration and defence",
         "Household goods, machines, electronics",
         "Recreation and other services", "Finance, business services",
         "Communication"]
REGIONS = ["Germany", "European Union", "United States", "Japan", "China",
           "India", "Rest of Africa", "World"]
TEN = {"India": "IN", "China": "CN", "United States": "US", "Mexico": "MX",
       "Brazil": "BR", "Russia": "RU", "Japan": "JP", "Germany": "DE",
       "United Kingdom": "GB", "Turkey": "TR"}

# Published totals, as the report gives them (R = read on the source page).
PEOPLE = 8.0e9                 # world population used for the physical figures
WORKERS = 3430e6               # people employed, the hours table (M)
WATER_WITHDRAWN_KM3 = 4000     # FAO (R)
WATER_SHARES = {"farms": 0.72, "industry": 0.15, "towns and services": 0.13}  # FAO AQUASTAT (R)
PIPE_LOSS_KM3 = 126            # Liemberger and Wyatt 2019 (R, secondary)
ENERGY_GJ = {"World": 73, "Germany": 119, "United States": 270, "China": 115, "India": 27}  # supply, a person a year (R)
DECENT_ENERGY_EJ = 156         # final energy, Kikstra and others 2021 (R)
BUILD_OUT_EJ = 290             # the same paper: less than 3/4 of a year of world final energy (R)
MATERIAL_T = {"World, measured here": 12.5, "Decent-life study": 6, "Germany": 72, "United States": 85}
MISSING_TEACHERS = 44e6        # UNESCO (R)
MISSING_HEALTH = 11e6          # WHO (R)
US_TASK_HOURS_A_DAY = {"Cooking and cleaning up": 0.71, "Care of children at home": 0.36}  # ATUS 2025 (R)


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def hm(hours_a_day):
    m = round(hours_a_day * 60)
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def per_day(hours_a_year):
    return hours_a_year / DAYS


def main():
    g = load("hours_by_buyer_pwt_groups.json")
    w = load("world_hours_pwt_result.json")
    u = load("unpaid_work_pwt_result.json")
    fl = load("food_hours_by_line_pwt_result.json")
    world = g["World"]
    WORLD_HOURS = sum(w["worked"]) * 1e6
    FOOD_ABOVE_NEED_HOURS = fl["hours_above_need"]

    print("1. PAID WORK BEHIND WHAT ONE PERSON GETS, WORLD AVERAGE")
    print(f"   {'':42s}{'hours a year':>14s}{'minutes a day':>15s}")
    for block, names in (("The ten essentials", ESSENTIALS), ("Everything else", OTHER)):
        tot = sum(world["per_person"][n] for n in names)
        for n in names:
            v = world["per_person"][n]
            print(f"   {n:42s}{v:14.0f}{per_day(v) * 60:15.1f}")
        print(f"   {block.upper():42s}{tot:14.0f}{per_day(tot) * 60:15.1f}   = {hm(per_day(tot))}, {tot / world['gets']:.1%}")
    print(f"   {'ALL':42s}{world['gets']:14.0f}{per_day(world['gets']) * 60:15.1f}   = {hm(per_day(world['gets']))}")
    print(f"   For each person in work: {WORLD_HOURS / WORKERS:.0f} hours a year, {WORLD_HOURS / WORKERS / 52:.1f} a week")

    print("\n2. GETS AND WORKS, FOR EACH PERSON EACH DAY")
    for r in REGIONS:
        x = g[r]
        print(f"   {r:16s} gets {hm(per_day(x['gets'])):>11s}   works {hm(per_day(x['works'])):>11s}"
              f"   gets/works {x['gets'] / x['works']:.2f}   worked outside {x['worked_outside']:.0%}")

    print("\n3. MINUTES A DAY BY CATEGORY AND REGION")
    print("   " + " " * 42 + "".join(f"{r[:9]:>10s}" for r in REGIONS))
    for n in ESSENTIALS + OTHER:
        print(f"   {n:42s}" + "".join(f"{per_day(g[r]['per_person'][n]) * 60:10.1f}" for r in REGIONS))

    print("\n4. UNPAID AND PAID WORK, FOR EACH ADULT (15 AND OVER) EACH DAY")
    tu = tp = ta = 0.0
    for c, code in TEN.items():
        row = u["rows"][c]
        a, un = row["adults"], row["unpaid"]
        paid = row["paid"]
        print(f"   {c:15s} unpaid {hm(un / a / DAYS):>11s}   paid {hm(paid / a / DAYS):>11s}"
              f"   unpaid/paid {un / paid:.2f}   women do {row['women_share']:.0%}"
              f"   women {hm(row['women_h_day'])}, men {hm(row['men_h_day'])}")
        tu, tp, ta = tu + un, tp + paid, ta + a
    print(f"   {'The ten':15s} unpaid {hm(tu / ta / DAYS):>11s}   paid {hm(tp / ta / DAYS):>11s}"
          f"   unpaid/paid {tu / tp:.2f}   {ta / 1e6:.0f} million adults, {ta / u['world_adults']:.0%} of the world's")
    print(f"   Unpaid {tu / 1e9:.0f} billion hours a year; paid {tp / 1e9:.0f} billion with paid leave taken out")

    us, us_adults = g["United States"], u["rows"]["United States"]["adults"]
    print("\n5. UNITED STATES: A TASK AT HOME BESIDE ITS PAID CATEGORY, FOR EACH ADULT EACH DAY")
    pairs = (("Cooking and cleaning up", ["Food", "Hotels and restaurants"]),
             ("Care of children at home", ["Education"]))
    for task, cats in pairs:
        paid = sum(us["per_person"][c] for c in cats) * us["population"]
        print(f"   {task:26s} {hm(US_TASK_HOURS_A_DAY[task]):>7s}   paid work behind {' + '.join(cats)}: "
              f"{paid / 1e9:.1f} billion hours a year, {hm(paid / us_adults / DAYS)}")

    print("\n6. PUBLISHED TOTALS, FOR ONE PERSON AND ONE DAY")
    litres = WATER_WITHDRAWN_KM3 * 1e12 / PEOPLE / DAYS
    print(f"   Water withdrawn: {litres:.0f} litres a person a day; " +
          "; ".join(f"{k} {litres * s:.0f}" for k, s in WATER_SHARES.items()))
    print(f"   Lost from town pipes: {PIPE_LOSS_KM3 * 1e12 / PEOPLE / DAYS:.0f} litres a person a day")
    for k, v in ENERGY_GJ.items():
        print(f"   Energy supply, {k}: {v} gigajoules a year = {v * 1e9 / 3.6e6 / DAYS:.0f} kilowatt-hours a day")
    need = DECENT_ENERGY_EJ * 1e18 / PEOPLE
    final_min = BUILD_OUT_EJ / 0.75
    print(f"   Decent-life final energy: {need / 1e9:.1f} gigajoules a year = {need / 3.6e6 / DAYS:.0f} kilowatt-hours a day")
    print(f"   World final energy is more than {final_min:.0f} exajoules = "
          f"{final_min * 1e18 / PEOPLE / 3.6e6 / DAYS:.0f} kilowatt-hours a person a day; the need is at most {DECENT_ENERGY_EJ / final_min:.0%} of it")
    for k, v in MATERIAL_T.items():
        print(f"   Materials, {k}: {v} tonnes a year = {v * 1000 / DAYS:.0f} kilograms a day")
    miss = MISSING_TEACHERS + MISSING_HEALTH
    print(f"   Missing teachers and health workers: {miss / 1e6:.0f} million = 1 worker in {WORKERS / miss:.0f}"
          f" (teachers 1 in {WORKERS / MISSING_TEACHERS:.0f}, health workers 1 in {WORKERS / MISSING_HEALTH:.0f})")
    print(f"   Food above the need: {FOOD_ABOVE_NEED_HOURS / 1e9:.0f} billion hours, {FOOD_ABOVE_NEED_HOURS / world['population']:.0f} hours a person a year, "
          f"{FOOD_ABOVE_NEED_HOURS / world['population'] / DAYS * 60:.1f} minutes a day; "
          f"{FOOD_ABOVE_NEED_HOURS / 2000 / 1e6:.0f} million full-time years of 2,000 hours; "
          f"{FOOD_ABOVE_NEED_HOURS / (miss * 2000):.1f} times the hours of the missing workers")

    print("\n7. CROP HOURS ON EACH LINE OF THE FOOD BALANCE")
    tot = fl["total_crop_hours"]
    for k, v in fl["hours"].items():
        print(f"   {k:38s}{v / 1e9:8.1f} billion{v / tot:7.1%}{v / world['population'] / DAYS * 60:7.1f} minutes a day")
    print(f"   {'all crop hours with suppliers':38s}{tot / 1e9:8.1f} billion{'':7s}{tot / world['population'] / DAYS * 60:7.1f} minutes a day")
    print(f"   animal farms {fl['animal_farm_hours'] / 1e9:.0f} billion; fishing {fl['fishing_hours'] / 1e9:.0f}; fibre crops {fl['fibre_hours'] / 1e9:.0f};"
          f" all food bought {fl['food_hours_bought'] / 1e9:.0f}; restaurants {fl['restaurant_hours'] / 1e9:.0f}")


def test():
    g = load("hours_by_buyer_pwt_groups.json")
    ok = True
    for r in REGIONS:
        x = g[r]
        parts = sum(x["per_person"][n] for n in ESSENTIALS + OTHER)
        good = abs(parts - x["gets"]) < 0.5
        ok &= good
        print(f"D1 {r:16s} categories add to the total: {parts:.1f} against {x['gets']:.1f}  {'pass' if good else 'FAIL'}")
    wd = g["World"]
    good = abs(wd["gets"] - wd["works"]) < 0.5
    ok &= good
    print(f"D2 the world gets what it works: {wd['gets']:.1f} against {wd['works']:.1f}  {'pass' if good else 'FAIL'}")
    WORLD_HOURS = sum(load("world_hours_pwt_result.json")["worked"]) * 1e6
    good = abs(wd["gets"] * wd["population"] - WORLD_HOURS) / WORLD_HOURS < 0.001
    ok &= good
    print(f"D3 hours a person x people = world hours: {wd['gets'] * wd['population'] / 1e9:.0f} against {WORLD_HOURS / 1e9:.0f} billion  {'pass' if good else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    test() if "--test" in sys.argv else main()
