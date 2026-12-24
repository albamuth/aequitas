"""Re-add the sums that the essentials report states.

Each line is one sum from 02-research/Report_essentials-produced-needed-lost.md:
the inputs as the report gives them, the result the report states, and how far
apart the two may be (rounding of the inputs). It measures nothing.

Run:  python check_report_sums.py      exit 1 if a sum does not hold
"""
import sys

P = 8.0e9          # people, as the report uses for physical figures
D = 365
W = 7992.9352e6  # people, 2022, the world row of the FAO food balance sheets
C = [  # (section, what, computed, stated, allowed relative gap)
    ("4", "fibre a person, kg: 132 Mt / people", 132e9 / P, 16.5, 0.01),
    ("4", "polyester share: 78 / 132", 78 / 132, 0.59, 0.01),
    ("4", "US textiles: 17.0 M short tons in tonnes", 17.0 * 0.9072, 15.4, 0.01),
    ("4", "EU hours a kg: 79 / 19", 79 / 19, 4.2, 0.02),
    ("4", "EU hours thrown away: 79 x 16 / 19", 79 * 16 / 19, 67, 0.01),
    ("4", "EU, all people: 67 h x 449 M, bn", 67 * 449e6 / 1e9, 30, 0.02),
    ("5", "floor a person, m2: 273 bn / people", 273e9 / P, 34, 0.01),
    ("5", "home floor, bn m2: 77% of 273", 0.77 * 273, 210, 0.01),
    ("5", "home floor a person: 210 bn / people", 210e9 / P, 26, 0.02),
    ("5", "built a year, bn m2: 12.7 M x 365", 12.7e6 * D / 1e9, 4.6, 0.01),
    ("5", "shortage, bn m2: 269 M x 60", 269e6 * 60 / 1e9, 16.1, 0.01),
    ("5", "years of building: 16.1 / 4.6", 16.1 / 4.6, 3.5, 0.01),
    ("5", "shortage / all floor: 16.1 / 273", 16.1 / 273, 0.059, 0.01),
    ("5", "shortage / home floor: 16.1 / 210", 16.1 / 210, 0.077, 0.01),
    ("5", "China empty homes / shortage: 190 M / 4 / 269 M", 190 / 4 / 269, 0.18, 0.03),
    ("5", "Japan unused / shortage: 3.9 / 269", 3.9 / 269, 0.014, 0.05),
    ("6", "20 litres for all, km3", 20 * P * D / 1e12, 58, 0.01),
    ("6", "50 litres for all, km3", 50 * P * D / 1e12, 146, 0.01),
    ("6", "100 litres for all, km3", 100 * P * D / 1e12, 292, 0.01),
    ("6", "towns: 13% of 4,000 km3 in litres a person a day", 0.13 * 4000e12 / P / D, 178, 0.01),
    ("6", "optimal need / withdrawn: 292 / 4,000", 292 / 4000, 0.07, 0.05),
    ("6", "pipe loss / basic need: 126 / 58", 126 / 58, 2.17, 0.01),
    ("8", "doctors + nurses + midwives, M", 29.1 + 12.7 + 2.2, 44.0, 0.001),
    ("8", "all health workers, M", 29.1 + 12.7 + 2.2 + 3.7 + 2.5 + 14.9, 65.1, 0.001),
    ("8", "threshold: people for each worker, 1,000 / 4.45", 1000 / 4.45, 225, 0.01),
    ("8", "257 bn hours in full-time workers, M", 257e9 / 2000 / 1e6, 129, 0.01),
    ("8", "15 M missing x 2,000 h / world hours", 15e6 * 2000 / 7344e9, 0.004, 0.05),
    ("9", "44 M teachers x 2,000 h / world hours", 44e6 * 2000 / 7344e9, 0.012, 0.01),
    ("2", "55 M missing workers x 2,000 h / world hours", 55e6 * 2000 / 7344e9, 0.015, 0.01),
    ("2", "55 M of 3,430 M workers: 1 in", 3430 / 55, 62, 0.01),
    ("2", "hours a person: 7,344 bn / 7,993 M", 7344e9 / W, 919, 0.001),
    ("2", "minutes a day: 919 x 60 / 365", 919 * 60 / D, 151, 0.001),
    ("2", "the ten shares, %", 28.1 + 4.1 + 17.1 + 0.03 + 0.08 + 5.1 + 5.4 + 12.7 + 2.1 + 3.7, 78.4, 0.001),
    ("2", "ten essentials: 5,760 / 7,344", 5760 / 7344, 0.784, 0.001),
    ("2", "46 weeks: 1,410 / 46", 1410 / 46, 30.7, 0.002),
    ("2", "46 weeks: 1,679 / 46", 1679 / 46, 36.5, 0.001),
    ("11", "energy bought, %: 156.4 / 7,344", 156.4 / 73.44, 2.1, 0.02),
    ("12", "materials bought, %: 272.5 / 7,344", 272.5 / 73.44, 3.7, 0.01),
    ("16", "US farming + fishing + forestry, M", 0.517 + 0.315 + 1.876, 2.71, 0.001),
    ("16", "extra fishing hours, bn: (130.1 - 61.8) M x 2,133", (130.1 - 61.8) * 2.133, 146, 0.01),
    ("10", "transport hours: 317 + 305 + 309", 317 + 305 + 309, 931, 0.001),
    ("10", "seat in use: 1.5 / 5 x 4%", 1.5 / 5 * 0.04, 0.012, 0.01),
    ("10", "people for each vehicle made: people / 92.7 M", P / 92.7e6, 86, 0.01),
    ("11", "166,754 TWh in exajoules", 166754 * 3.6e-3, 600, 0.001),
    ("11", "US rejected: 62.3 / 94.6", 62.3 / 94.6, 0.66, 0.01),
    ("11", "final / supply, 2019: 418 / 606", 418 / 606, 0.69, 0.01),
    ("11", "decent life / final: 156 / 418", 156 / 418, 0.37, 0.01),
    ("11", "final energy floor: 290 / 0.75", 290 / 0.75, 387, 0.001),
    ("12", "extraction, bn t", 47.0 + 26.7 + 15.9 + 10.1, 99.7, 0.001),
    ("12", "tonnes a person: 99.7 bn / people", 99.7e9 / P, 12.5, 0.01),
    ("12", "6 tonnes for all, bn t", 6 * P / 1e9, 48, 0.001),
    ("12", "one American / decent life: 85 / 6", 85 / 6, 14, 0.02),
    ("13", "Germany, bn hours: 1,340 x 45.6 M workers", 1340 * 45.6e6 / 1e9, 61.1, 0.01),
    ("13", "Germany factor: 61.1 / 75.7", 61.1 / 75.7, 0.81, 0.01),
    ("14", "Germany unpaid, bn h: 3.15 x 72.8 M x 365", 3.15 * 72.8e6 * D / 1e9, 84, 0.01),
    ("14", "ILO a year, bn h: 16.4 x 365", 16.4 * D, 5986, 0.001),
    ("14", "US unpaid, bn h: 3.32 x 283.0 M x 365", 3.32 * 283.0e6 * D / 1e9, 343, 0.001),
    ("14", "US paid, bn h: 3.03 x 283.0 M x 365", 3.03 * 283.0e6 * D / 1e9, 313, 0.001),
    ("14", "ten countries: 3,306 / 4,078", 3306 / 4078, 0.81, 0.01),
    ("16", "hours a worker: 7,625 bn / 3,448 M", 7625e9 / 3448e6, 2211, 0.001),
    ("16", "a week: 2,211 / 52", 2211 / 52, 42.5, 0.001),
    ("16", "57.6% of 6,067 M adults", 0.576 * 6067, 3495, 0.001),
    ("16", "six countries, bn h", 1728 + 1317 + 299 + 194 + 110 + 57, 3704, 0.001),
    ("16", "US farms: 1.1 bn h / 2.71 M", 1.1e9 / 2.71e6, 406, 0.001),
    ("16", "fishing: 277 bn h / 61.8 M", 277e9 / 61.8e6, 4480, 0.001),
    ("3", "food waste a person a day, grams: 1.05 bn t", 1.05e15 / P / D, 360, 0.01),
    ("3", "thrown away, share of the energy above the need: 2.6 / 5.5", 2.6 / (30.6 - 25.1), 0.47, 0.01),
]
bad = 0
for sec, what, got, stated, tol in C:
    ok = abs(got - stated) <= tol * abs(stated) + 1e-12 or abs(got - stated) / abs(stated) <= max(tol, 0.006)
    bad += not ok
    print(f"{'pass' if ok else 'FAIL'}  section {sec:>2}  {what:<58} {got:10.4g}  report: {stated:g}")
print(f"{len(C) - bad} of {len(C)} sums hold")
sys.exit(1 if bad else 0)
