#!/usr/bin/env python3
"""
agriculture_rows.py -- farming, fishing and forestry in the hours table, added
together and set against the national count of people in agriculture.

The national count (ILO, 2022) covers farming, fishing and forestry together, so
only the sum of the three rows can be compared with it. EXIOBASE 3, 2022, the
table as it is: paid leave is not taken out.

Run:  python agriculture_rows.py          prints the table
      python agriculture_rows.py --test   self-tests
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "employment-rows-check"))
from check_rows import FARM_N, FISH, load          # noqa: E402

# People employed in agriculture, 2022, millions: 02-research/Data_essentials-evidence-tables.md
COUNT = {"US": 2.71, "IN": 232.2, "CN": 177.8, "World": 922.9}
NAMES = {"US": "United States", "IN": "India", "CN": "China", "World": "World"}


def rows():
    reg, sec, people, hours = load()
    first = [s for r, s in zip(reg, sec) if r == reg[0]]
    farm = set(first[:FARM_N])
    forestry = [s for s in first if s.startswith("Products of forestry")]
    assert len(forestry) == 1, forestry
    out = {}
    for i, (r, s) in enumerate(zip(reg, sec)):
        k = "farm" if s in farm else "fish" if s == FISH else "forest" if s == forestry[0] else None
        if k:
            for rr in (r, "World"):
                d = out.setdefault(rr, {"farm": [0.0, 0.0], "fish": [0.0, 0.0], "forest": [0.0, 0.0]})
                d[k][0] += people[i] / 1e6
                d[k][1] += hours[i] / 1e9
    return out


def main():
    o = rows()
    print("MILLIONS OF PEOPLE (and billion hours a year)")
    print(f"{'':15s}{'farming':>17s}{'fishing':>17s}{'forestry':>17s}{'sum':>17s}{'national':>10s}{'ratio':>7s}{'h each':>8s}")
    for r, n in COUNT.items():
        d = o[r]
        p, h = sum(v[0] for v in d.values()), sum(v[1] for v in d.values())
        cells = "".join(f"{v[0]:9.3f} ({v[1]:5.1f})" for v in d.values())
        print(f"{NAMES[r]:15s}{cells}{p:9.3f} ({h:5.0f}){n:10.2f}{p / n:7.2f}{h / p * 1000:8.0f}")
    print("\nPeople in forestry for each person in farming:")
    for r in ("US", "CA", "JP", "FR", "DE"):
        print(f"   {r}  {o[r]['forest'][0] / o[r]['farm'][0]:.2f}")


def test():
    o = rows()
    ok = True
    for k in ("farm", "fish", "forest"):
        a, b = o["World"][k][0], sum(d[k][0] for r, d in o.items() if r != "World")
        good = abs(a - b) < 1e-6 * a
        ok &= good
        print(f"{'pass' if good else 'FAIL'} A1 {k}: the regions add to the world, {a:.1f} million")
    good = len(o) == 50
    ok &= good
    print(f"{'pass' if good else 'FAIL'} A2 49 regions and the world: {len(o)}")
    good = abs(o["US"]["farm"][0] - 0.5167) < 0.0001 and abs(o["World"]["fish"][0] - 130.1) < 0.1
    ok &= good
    print(f"{'pass' if good else 'FAIL'} A3 the farm and fishing rows match employment-rows-check/RESULTS.md")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    test() if "--test" in sys.argv else main()
