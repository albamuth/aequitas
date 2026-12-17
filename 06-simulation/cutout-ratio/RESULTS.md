# Cutout ratio — results

> **Date:** 2026-12-16 · **Code:** [`cutout_ratio.py`](cutout_ratio.py) · **Status:** 4 of 4 self-tests pass. **The cutout table is NOT sourced.** Its masses are declared from memory of typical US retail-cut yields. No network tonight, and no cutout table exists in the project or in `06-simulation/data/`. Every number below is only as good as that table.

## 1. The question

> From a sourced beef carcass cutout table (named retail cuts with masses per carcass), compute for each cut the ratio between its figure read as its own co-product (whole process against the cut's mass) and read as a mass-share split of the beef. Report the median and the largest ratio, and the share of carcass mass in cuts whose ratio exceeds 10.

## 2. Declared outcomes

**Honest note: I wrote these after the code and before reading the output, not before the first run of the code's self-tests.**

- **L1 (level):** median ratio is between 20 and 60 on a table of about 35 cuts.
- **L2 (level):** largest ratio is above 100, because the smallest named cuts (hanger, tender) are under 1% of the beef.
- **L3 (level):** more than 90% of mass is in cuts with ratio above 10.
- **Could it fail?** Yes, in part. L1–L3 depend on the mass table and can fail. **The ratio itself cannot fail:** it equals `M / m_i`. The process cost `T` cancels (self-test 2). So the result is a statement about the shape of a table, and no weighting model, no energy figure and no labour figure enters.

## 3. The numbers

Ratio for cut `i` = (T ÷ m_i) ÷ (T ÷ M) = **M ÷ m_i**, where `m_i` is the cut's mass and `M` is the mass of "the beef".

| Reading of `M` | M, kg | Median ratio | Largest ratio | Share of cut mass with ratio > 10 |
|---|--:|--:|--:|--:|
| A — sum of 35 declared cuts | 216.6 | **54.1** | **433.2** (hanger, 0.5 kg) | **72.3%** (156.6 of 216.6 kg) |
| B — whole hot carcass, 380 kg | 380.0 | 95.0 | 760.0 | 72.3% |
| C — 32 named cuts only (no ground, stew, organs) | 138.6 | 37.1 | 277.2 | 89.9% |

Share in column 5 is cut mass (kg) over cut mass, so reading B's share is the same as A's. Cuts at or below ratio 10: ground beef (60 kg, ratio 3.6) only. Cuts between 10 and 20: chuck roast, top round, bottom round, liver.

**Spread** (5,000 draws, every cut mass × lognormal(0, 0.35), seed 20261216; a sensitivity sweep, not a distribution of truth), reading A:

| | p5 | p50 | p95 |
|---|--:|--:|--:|
| Median ratio | 46.8 | 58.2 | 74.6 |
| Largest ratio | 313 | 492 | 850 |
| Share of mass with ratio > 10 | 59% | 72% | 83% |

Worked example: hanger steak, 0.5 kg of 216.6 kg. Whole process against 0.5 kg is 1/0.5 = 2.0 T per kg. Mass-share split gives 1/216.6 = 0.0046 T per kg. Ratio 2.0 ÷ 0.0046 = 433.

**Against the level in the request.** The 41.7× on the illustrative steer sits below the table's median (54.1) in reading A and at about 0.77 of it. It sits near the median of reading C (37.1). Outcomes: L1 **pass** (54.1 in 20–60), L2 **pass** (433 > 100), L3 **fail** (72.3% < 90%; 89.9% only when ground beef, stew and organs are removed).

## 4. What this does not show

1. **The table is not sourced.** The masses are from memory, with no citation re-read. A real USDA or extension cutout will move every figure. Only the shape (many small cuts, one large trim pool) is robust.
2. **The ratio is a property of the masses alone.** `T` cancels. It does not measure any real hours, energy or pollution gap. Nothing here tests the weighting.
3. **It assumes every cut passes the whole process** (the worst case for reading 10a). A cut that leaves a step early has a lower 10a figure (Foundations §3.8, seven-step steer), so the real gap is smaller than M ÷ m_i for those cuts.
4. **The reading of "the beef" (`M`) is a choice.** Readings A, B and C differ by a factor of 1.8 on the median. The request does not say which one.
5. **Ground beef and stew are pooled trim, not named cuts.** Whether they belong in the share is a choice (reading C removes them).
6. **No record is checked for mass loss** (bone, fat, shrink), so the table's masses may not close to the carcass mass.

## 5. Command and seed

`python -I 06-simulation/cutout-ratio/cutout_ratio.py` — seed `20261216`, 5,000 draws, under 1 second, no files written.
