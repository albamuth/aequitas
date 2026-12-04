# Hive hours — results

> **Date:** 2026-12-01 · **Code:** [`hive_hours.py`](hive_hours.py) · **Status:** partial. The sourced figure is second-hand and unopened. No network tonight.

## 1. The question

> Hours of labour (and materials/energy) in one honeybee colony-year that BOTH honey and beeswax pass through, from a sourced hobby or small-apiary time study. Report hours per colony-year, the source, and whether two colonies kept by one household cross 27.6 h/yr (1% of 2,760 h).

## 2. Declared before running

| # | Outcome | Kind |
|---|---|---|
| O1 (level) | The only sourced figure, 650 h ÷ 65 colonies, reproduces **10.0 h/colony-yr** and **0.72%** of 2,760 h for two colonies | Level |
| O2 (level) | The break-even is **13.8 h per colony** for two colonies. If a plausible small-scale reading sits above 13.8, the answer is "crosses" | Level |
| O3 (change) | If a small share of the 650 h is per-apiary fixed time, the per-colony figure rises at two colonies. The question is how small a share flips the verdict | Change |
| O4 (limit) | If no sourced small-apiary study is available, the report says so and does not invent one | Rule |

## 3. The numbers

**Sourced figure (second-hand).** Mississippi State University Extension, publication P4214, *Economic Considerations of Honey Production*, Budget 2: 650 h across a 65-colony apiary, tasks not itemised. This is the figure @unspent quoted; the outreach record states it was **not opened** by the agent. I could not open it either (no network). **Mark it unverified.** Link: search "MSU Extension P4214" — no URL verified.

| | Hours |
|---|--:|
| Per colony-year, 650 ÷ 65 | **10.0** |
| Two colonies | **20.0** = 0.72% of 2,760 h |
| The line, 1% of 2,760 h | **27.6** h/yr for the household |
| Break-even per colony, two colonies | **13.8** h |

**What would flip it.** Assumption (mine, unsourced): a share of the 650 h is fixed per apiary (travel, kit, records) and does not shrink when a keeper has two colonies.

| Fixed share of the 650 h | h/colony at 2 colonies | Household h | % of 2,760 | Crosses 1%? |
|--:|--:|--:|--:|---|
| 0% | 10.0 | 20.0 | 0.72% | no |
| 1% | 13.2 | 26.3 | 0.95% | no |
| 2% | 16.3 | 32.6 | 1.18% | **yes** |
| 5% | 25.8 | 51.5 | 1.87% | yes |
| 10% | 41.5 | 83.0 | 3.01% | yes |

**The verdict flips at a fixed share of 1.21% of the 650 h, which is 7.8 h a year of per-apiary time.** A keeper who drives to the hives, buys and fits kit, and keeps records can spend more than 7.8 h a year on that alone. Break-even for 1, 2, 5 and 10 colonies: 27.6, 13.8, 5.5 and 2.8 h per colony.

**Shared steps.** The request asks for hours that both honey and beeswax pass through. The MSU figure does not itemise tasks, so **I cannot split it into shared steps (inspection, feeding, mite control) and honey-only or wax-only steps (extracting, bottling, rendering).** Hours per colony-year for the shared steps: **not found.**

## 4. What this does not show

- **No small-apiary time study was found or opened.** The one figure is from a 65-colony budget, second-hand, with no tasks listed.
- **The fixed-share model is my assumption.** It shows how little would flip the answer. It does not say what the real fixed share is.
- **No split into shared and separate steps.** Foundations §3.8 divides a joint process by the steps each co-product passed. Without task hours, the shared share is unknown.
- **Materials and energy are not covered.** Feed, fuel, equipment wear and wax foundation were not sized.
- **The 2,760 h household base is one reading** (two adults at 1,380 h, §3.9), not a fact about any household. It also moves with the essential list.
- **Hours of hobby keepers who enjoy it.** Under A1, time spent only for pleasure is not work; how much of a hobby keeper's time counts is a network rule and is not tested here.

## 5. Command and seed

`python 06-simulation/hive-hours/hive_hours.py` — deterministic, no seed. Output: [`RUN.txt`](RUN.txt).
