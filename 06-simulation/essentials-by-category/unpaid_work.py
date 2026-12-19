#!/usr/bin/env python3
"""
unpaid_work.py -- unpaid care and domestic work by country, beside paid hours.

Hours a day (women, men, aged 15 and over): UN Statistics Division and UN Women,
read on Our World in Data on 2026-12-18 (the latest survey of each country).
People aged 15 and over, 2023: UN World Population Prospects 2024, read on Our
World in Data. Paid hours, 2022: world_hours_result.json.
One assumption: half of the people aged 15 and over are women.

Run:  python unpaid_work.py
      python unpaid_work.py --test      # U1, U2
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PWT = "--pwt" in sys.argv          # use the hours with paid leave taken out (hours_per_worker.py)
SUF = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, f"world_hours{SUF}_result.json")))
OUT = os.path.join(HERE, f"unpaid_work{SUF}_result.json")

# country: (table region, women h/day, men h/day, people 65+, people 15-64)
DATA = {
    "India":          ("IN", 5.37, 0.70, 99_512_180, 978_190_679),
    "China":          ("CN", 3.68, 1.42, 203_619_039, 982_925_266),
    "United States":  ("US", 3.70, 2.42, 59_807_713, 223_169_392),
    "Japan":          ("JP", 3.53, 0.90, 36_646_281, 73_116_310),
    "Russia":         ("RU", 3.91, 1.73, 24_137_359, 95_816_747),
    "Brazil":         ("BR", 2.83, 1.37, 22_444_932, 146_595_893),
    "Germany":        ("DE", 3.77, 2.53, 19_250_421, 53_514_286),
    "United Kingdom": ("GB", 3.84, 2.94, 13_195_731, 43_512_530),
    "Mexico":         ("MX", 5.14, 2.04, 10_357_178, 87_049_387),
    "Turkey":         ("TR", 4.60, 0.89, 8_725_567, 59_482_915),
    "Kenya":          (None, 4.49, 0.87, 1_609_222, 33_003_942),
}
WORLD_ADULTS = 808_366_312 + 5_258_236_097
ILO_HOURS_A_DAY = 16.4e9          # ILO 2018: 64 countries, two thirds of the working-age people


def run():
    rows = {}
    for c, (reg, w, m, old, mid) in DATA.items():
        adults = old + mid
        unpaid = (w + m) / 2 * adults * 365
        paid = sum(O["worked_by_region"][reg]) * 1e6 if reg else None
        rows[c] = dict(adults=adults, women_h_day=w, men_h_day=m, unpaid=unpaid, paid=paid,
                       unpaid_per_adult=(w + m) / 2 * 365,
                       paid_per_adult=(paid / adults) if paid else None,
                       women_share=w / (w + m))
    named = [c for c in rows if rows[c]["paid"]]
    tot = dict(unpaid=sum(rows[c]["unpaid"] for c in named), paid=sum(rows[c]["paid"] for c in named),
               adults=sum(rows[c]["adults"] for c in named))
    out = dict(rows=rows, ten=tot, world_adults=WORLD_ADULTS, ilo_year=ILO_HOURS_A_DAY * 365,
               world_paid=sum(O["worked"]) * 1e6)
    json.dump(out, open(OUT, "w"), indent=1)
    return out


def show(o):
    print(f"{'country':<16}{'adults M':>9}{'women h/d':>10}{'men h/d':>9}{'women %':>8}"
          f"{'unpaid bn h':>12}{'paid bn h':>11}{'unpaid/paid':>12}{'unpaid h/adult':>15}{'paid h/adult':>13}")
    for c, r in o["rows"].items():
        p = r["paid"]
        print(f"{c:<16}{r['adults'] / 1e6:9.1f}{r['women_h_day']:10.2f}{r['men_h_day']:9.2f}{100 * r['women_share']:8.0f}"
              f"{r['unpaid'] / 1e9:12.1f}" + (f"{p / 1e9:11.1f}{r['unpaid'] / p:12.2f}" if p else f"{'':>11}{'':>12}")
              + f"{r['unpaid_per_adult']:15.0f}" + (f"{r['paid_per_adult']:13.0f}" if p else ""))
    t = o["ten"]
    print(f"\nthe 10 countries with paid hours: adults {t['adults'] / 1e6:.0f} M ({100 * t['adults'] / o['world_adults']:.0f}% of the world's), "
          f"unpaid {t['unpaid'] / 1e9:.0f} bn h, paid {t['paid'] / 1e9:.0f} bn h, ratio {t['unpaid'] / t['paid']:.2f}")
    print(f"ILO: {o['ilo_year'] / 1e9:.0f} bn h a year in 64 countries; world paid hours {o['world_paid'] / 1e9:.0f} bn")
    print(f"if the rest of the world's adults did unpaid work at the rate of the 10: "
          f"{t['unpaid'] / t['adults'] * o['world_adults'] / 1e9:.0f} bn h a year")


def test(o):
    bad = 0
    r = o["rows"]["India"]
    x = r["unpaid"] / r["paid"]
    ok = 0.5 <= x <= 1.5
    print(("pass" if ok else "FAIL"), f"U1: India unpaid/paid {x:.2f}")
    bad += not ok
    u = o["ten"]["unpaid"] / 1e9
    ok = 2000 <= u <= 4500
    print(("pass" if ok else "FAIL"), f"U2: {u:.0f} billion hours")
    bad += not ok
    return bad


if __name__ == "__main__":
    o = run()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
