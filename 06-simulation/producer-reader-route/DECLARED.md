# Declared before running (2026-12-17)

Request `sr-20261026-for-a-small-producer-of-an-early-leaving-co-`.

Route (a): producer buys and runs its own boundary instruments, H = 40 h per cut per year (resolution_tax.py default).
Route (b): a third-party reader is credited hours to visit and read one independent mass meter per boundary.

Hand calculation at the defaults (f = 0.5, T = 3 h, D = 5, r = 0.5 h, s_min = 4, p = 0.05, B = 1,000 kg), k = 1 boundary:

| # | Kind | Declared outcome | What would falsify it |
|---|---|---|---|
| O1 | **Level** | Route (a) at Q = 100 kg/yr reads **0.40 h/kg** (40 / 100), eight times the plant's own 0.05 h/kg of labour | Code returns anything outside 0.40 ± 0.01 |
| O2 | **Level** | At Q = 10^7 kg/yr, route (b) costs **5 to 30 times** route (a) per kg (hand figure about 14x: 5.7e-5 against 4e-6 h/kg) | Ratio outside 5..30 |
| O3 | **Level** | At defaults the cross sits between 10^5 and 10^6 kg/yr (hand figure 3.6e5 at k = 1) | No cross in 1e2..1e7, or outside 1e5..1e6 |
| O4 | Change | (b) is cheaper below the cross and (a) above it | (b) dearer at every scale, or the order flipped |
| O5 | Change | Raising boundaries from k = 1 to k = 3 moves the cross up, by less than a factor of 2 (hand figure 1.57x) | Cross falls, or rises 2x or more |
| O6 | Spread | In a Monte Carlo over the uncertain inputs, **at least 70%** of draws have a cross inside 1e2..1e7 | Fewer than 70% |

Note on O4/O6: (b) can only be cheaper if the reader's visit hours are below the run share of H, (1 - f) H. At f near 1 (the meter is nearly all of the 40 h) it never is. O6 tests that.
