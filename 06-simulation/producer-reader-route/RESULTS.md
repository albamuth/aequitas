# Results: own instruments against a credited third-party reader

> **Date:** 2026-12-17 · **Request:** `sr-20261026-for-a-small-producer-of-an-early-leaving-co-`

## 1. The question

> For a small producer of an early-leaving co-product, compare two routes to a fine chain reading: (a) buying and running its own boundary instruments at resolution_tax.py's default price of 40 h per cut, against (b) crediting a third-party reader's hours to visit and read one independent mass meter per boundary at a stated sampling rate. Report hours per kg of output for each route across producer scale 10^2 to 10^7 kg a year, and the scale at which they cross.

## 2. Outcomes declared before running

Full table in [`DECLARED.md`](DECLARED.md). Level outcomes: O1 route (a) reads 0.40 h/kg at 100 kg; O2 route (b) costs 5 to 30 times route (a) at 1e7 kg; O3 the cross at defaults lies between 1e5 and 1e6 kg a year. Change outcomes: O4 (b) cheaper below the cross, (a) above; O5 three boundaries move the cross up by under 2x. Spread outcome: O6 at least 70% of Monte Carlo draws have a cross in range.

**All six held.** See section 6 for why O3 and O6 are weaker than they look.

## 3. The model, in short

- Route (a): `k × 40 h` a year, so `k × 40 / Q` h/kg. A producer can fund a cut only from 40,000 kg a year (2% of labour at 0.05 h/kg), as in resolution_tax.py.
- Route (b): the independent meter is hardware of the same class, so each boundary still costs `f × 40 h` (f = hardware share of the 40 h, default 0.5). The reader makes `s` visits a year. A visit costs `T/D` h of travel (3 h round trip shared by 5 producers) plus `r` = 0.5 h per meter. `s = max(4, p·Q/B)`: a quarterly floor, rising with output when 5% of 1,000 kg batches are sampled.
- Cross, when the sampled term sets the visits: **`Q* = k (1 − f) H B / (p (T/D + k r))`**. Self-test checks the bisected cross equals this.

## 4. The numbers (defaults; hours per kg of output)

| Q kg/yr | (a) h/kg, k=1 | (b) h/kg, k=1 | (b)/(a) | Reader visits a year | (a) affordable? |
|--:|--:|--:|--:|--:|---|
| 100 | 0.400 | 0.244 | 0.61 | 4 | no |
| 1,000 | 0.0400 | 0.0244 | 0.61 | 4 | no |
| 10,000 | 4.0e-3 | 2.44e-3 | 0.61 | 4 | no |
| 100,000 | 4.0e-4 | 2.55e-4 | 0.64 | 5 | yes |
| 1,000,000 | 4.0e-5 | 7.5e-5 | 1.87 | 50 | yes |
| 10,000,000 | 4.0e-6 | 5.7e-5 | 14.25 | 500 | yes |

At three boundaries: (a) 1.2 h/kg at 100 kg and 1.2e-5 at 1e7; (b) 0.684 and 1.11e-4.

**The cross at defaults: 364,000 kg a year at one boundary (a year's cost 40 h each route), 571,000 kg at three (120 h each).** Below it the reader is cheaper by a factor of about 1.6 (absolute: 4 reader visits plus half-price meter is 24.4 h a year against 40 h). Above it the producer's own route wins, by 14x at 1e7 kg.

**Spread.** One input at a time, the cross at k=1 moves: f 0.25 / 0.5 / 0.75 gives 5.4e5 / 3.6e5 / 1.8e5; sampled fraction p 0.01 / 0.05 / 0.2 gives 1.8e6 / 3.6e5 / 9.1e4; batch size B 100 / 1,000 / 10,000 gives 3.6e4 / 3.6e5 / 3.6e6. The cross is **proportional to B/p**. At f = 0.9 there is no cross, because the meter is nearly all of the 40 h and the reader adds to it.

**Monte Carlo** (20,000 draws, f 0.25–0.75, T 1–6 h, D 2–10, r 0.25–1 h, s_min 2/4/12, p 0.01–0.2, B 100–10,000 kg):

| | Cross inside 1e2..1e7 | (b) never cheaper | (b) cheaper everywhere | Cross p10 / median / p90 (kg a year) |
|---|--:|--:|--:|---|
| k = 1 | 85.5% | 13.2% | 1.3% | 3.6e4 / 3.2e5 / 2.8e6 |
| k = 3 | 93.8% | 3.1% | 3.1% | 5.4e4 / 4.6e5 / 3.6e6 |

## 5. What it says, in plain words

- **Below about 40,000 kg a year nobody can fund their own cut** (at the 2% rule), yet route (b) costs 4 visits a year, about 24 h. The small producer's per-kg cost under (b) is real but about 40% under (a)'s nominal 40 h.
- **Route (b) is cheaper per kg for small producers and dearer for big ones.** The reader's cost grows with output (more batches to sample); an owned instrument's does not.
- **The cross lands in the hundreds of thousands of kg.** That is a producer of roughly 300 to 600 tonnes a year.

## 6. What this does not show

1. **The cross is set by my sampling rule.** It is proportional to B/p (batch size over sampled fraction). I chose 5% of 1,000 kg batches. A network that sets p = 0.2 puts the cross near 9e4 kg; p = 0.01 puts it near 1.8e6. O3 and O6 held partly because those inputs sit inside the range I declared. The result is a formula with a stated dependence, not a measurement.
2. **The hardware split f is invented.** Nothing in the project says how much of the 40 h per cut is the meter and how much is running it. If the meter is more than about 85% of it, route (b) is never cheaper. The 40 h itself is a placeholder in `resolution_tax.py`, not a measured cost.
3. **The two routes do not buy the same thing.** Route (a) buys a lower figure with no check. `../false-passage/` shows a producer-read meter catches a false claim only at its false-alarm rate (0.3–1.7%), and a third-party one 99.7–100% at noise up to 2%. Route (b) buys the reading and its verification. A like-for-like price for (a) would add the cost of some outside check. This run does not price that.
4. **Detection is not tied to the sampling rate.** A systematic lie shows on every visit, so 4 visits a year would see it. A lie in one batch is caught with probability p. The run does not model lies, so it does not say which sampling rate gives a stated catch rate.
5. **Who owns the independent meter is still open.** `false-passage` assumed an independent meter exists. This run prices it as hardware the producer still pays for; it does not show that a producer cannot capture it.
6. **One producer, one reader.** The reader's travel is split over D = 5 producers by assumption. In thin areas D falls to 2 and the cross falls to 2e5 kg.
7. **Reader hours are counted as plain hours.** Whether a reader's credited hours land as debit on the producer, on the network's subscribers (Foundations 4.7), or on nobody is a network rule, not modelled. The figures are hours of work, not who takes them on.
8. **Hours per kg here are checking hours only.** They are not the producer's labour (0.05 h/kg) and are not in the published cost figure (Foundations 4.3).

## 7. Command and seed

```
python -I 06-simulation/producer-reader-route/reader_route.py
python -I 06-simulation/producer-reader-route/reader_route.py --test
```
Seed 20261217 (Monte Carlo draws only). Run output: [`run_output.txt`](run_output.txt). 7/7 self-tests pass.
