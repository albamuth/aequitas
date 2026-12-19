# Children's share of the 1,380 h/yr anchor, and a child's consumption by age

> **Version:** 0.1
> **Date:** 2026-12-18

**Script:** [`child_split.py`](child_split.py) · 6 self-tests pass · transcript [`RUN.txt`](RUN.txt) · outcomes declared first in [`DECLARED_BEFORE_RUN.md`](DECLARED_BEFORE_RUN.md)

## 1. The question (request `sr-20261031-split-the-1-380-h-yr-median-adult-anchor-int`)

> Split the 1,380 h/yr median-adult anchor into (a) the adult's own consumption and (b) children's consumption that track1_embodied_hours.py lines 130-133 loads onto adults. Then give a child's consumption in h/yr by age band (0-4, 5-11, 12-17), split into the narrow essentials basket and the rest. Declare the child equivalence scale used.

## 2. Outcomes declared before running

| # | Kind | Statement | Result |
|---|---|---|---|
| L1 | Level | Children's load is 8% to 20% of 1,380 h (110 to 275 h) | **Held.** 15.4%, 212 h |
| L2 | Level | A child aged 12-17 consumes 0.6 to 1.0 of one median adult's own hours | **Held.** 998 ÷ 1,166 = 0.86 |
| L3 | Level | A child aged 0-4 consumes under 0.4 of one median adult's own hours | **Held, barely.** 418 ÷ 1,166 = 0.36 |
| L4 | Level | 1,276 × 335/259 × 0.80 + Track 2+4 reaches 1,380 | **Held, but weak.** Track 2+4 needed is 60 h, inside the stated 32-93 h. The 60 is the remainder, so only the range can fail |
| C1 | Change | Load order: OECD-modified < category-specific < equal per head | **Held.** 168 < 212 < 347 h |
| C2 | Change | The Monte Carlo interval is narrower than the gap from OECD-modified to equal per head | **Held.** Interval 35 h, gap 179 h. See "does not show" 1: this tests my own ranges only |

## 3. The numbers

### 3a. The split of the anchor

The anchor is hours of other people's work behind one **median** US adult's yearly consumption. Median adult = mean adult × 0.80, the factor in `track1_embodied_hours.py` line 133.

| | Adult's own (a) | Children's load (b) | Share (b) |
|---|--:|--:|--:|
| **Category-specific scale, central** | **1,168 h** | **212 h** | 15.4% |
| Same, Monte Carlo median [5%, 95%] | 1,166 [1,149, 1,184] | 214 [196, 231] | 15.5% [14.2, 16.7] |
| OECD-modified scale (child 0.3 / 0.3 / 0.4 of an adult) | 1,212 h | 168 h | 12.2% |
| OECD original (child 0.5) | 1,162 h | 218 h | 15.8% |
| Equal per head (child 1.0) | 1,033 h | 347 h | 25.1% |

Both columns add to 1,380 h. Children are 76 M of 335 M people, 22.7%.

### 3b. One child, h/yr, same basis (median household, 0.80 factor, anchor total 1,380)

| Age band | Narrow basket | Rest | **Total** | Total ÷ adult's own 1,166 h |
|---|--:|--:|--:|--:|
| 0-4 | 224 [184, 264] | 194 [121, 269] | **418** [334, 503] | 0.36 |
| 5-11 | 216 [184, 247] | 503 [416, 591] | **719** [627, 811] | 0.62 |
| 12-17 | 285 [249, 321] | 712 [603, 821] | **998** [881, 1,111] | 0.86 |

Brackets are the 5th and 95th percentile of 20,000 draws over the weight ranges in the script.

**Terms.** *Narrow basket*: food eaten at home, clothing and footwear, shelter services and utilities, housing structure (46 h, Track 2 mid-point), health and social care including drugs. This is the narrow basket of [`../essentials-basket/RESULTS.md`](../essentials-basket/RESULTS.md). *Rest*: everything else, including all schooling. Ages 5-11 are the smallest narrow figure, because child health weights fall after age 4 while food and clothing weights rise.

### 3c. The equivalence scale used (declared)

Not one number. A weight per child, **adult = 1**, set for each category and band, sampled uniformly between the low and high values in `W` in the script. Central values:

| Category | 0-4 | 5-11 | 12-17 |
|---|--:|--:|--:|
| Food at home | 0.30 | 0.55 | 0.90 |
| Clothing | 0.35 | 0.50 | 0.80 |
| Shelter, utilities, housing structure | 0.50 | 0.50 | 0.50 |
| Health and social care (includes childcare) | 0.45 | 0.25 | 0.25 |
| All other goods and services | 0.25 | 0.45 | 0.80 |
| Schooling | not a weight: 3% of schooling hours (range 0-6%) at ages 0-4, 60% (50-70%) at ages 5-17 split evenly, the rest adult | | |

The three cross-check scales in 3a use one weight for every category. A second adult in a household takes weight 1 here, not the 0.5 of the OECD scale, because the split is per head and not per household.

### 3d. What this does to the joiner sum (illustration, not a result)

Foundations §4.4 counts every year of a joiner's childhood on the joiner at the adult rate: 40 × 1,380 = 55,200 h. Under a network that books a minor's consumption to the minor (Pledges ruling 8), a joiner at forty has, on these figures:

| | h |
|---|--:|
| Childhood, 5 y × 418 + 7 y × 719 + 6 y × 998 | 13,111 |
| Adult years 18-40, 22 × 1,168 | 25,696 |
| **Debit `D`, childhood booked to the child** | **38,807** |
| `ρ·C` at `F` = 2, ρ = 1.2: 1.2 × 40 × 365 × 2 | 35,040 |
| **Margin `ρ·C − D`** | **−3,767** |

At 1,380 for all 40 years it is 35,040 − 55,200 = −20,160 h. So the margin at `F` = 2 stays negative under either method and is smaller in size by 16,393 h. The break-even `ρ·F` falls from 1,380 ÷ 365 = 3.78 to 38,807 ÷ (40 × 365) = 2.66 h/day. **Caveat:** the adult years use 1,168 h for all of ages 18-40. A median person aged 25-40 also raised children, and the children's consumption they gave stays on them (§2.6 rule 3), so their real `D` is higher than 1,168 a year in those years. This table does not count it.

## 4. What this does not show

1. **No measurement of children is in this result.** No table on disk gives consumption by age (the CE file is by income fifth, the HBS files by income fifth). Every child weight in 3c is an assumption of mine. The Monte Carlo spread (35 h on 212) is **only the spread of my own weight ranges**. The honest spread is the gap between scales: 168 h (OECD-modified) to 347 h (equal per head). The category-specific central value is not more true than the others; it is a more detailed guess.
2. **Part (b) is entailed by the scale.** Whoever sets the weights sets the answer, so no run of this model could contradict the scale. The three declared level outcomes test whether the weights give plausible sizes, not whether children consume that much.
3. **Schooling drives the oldest band.** 60% of 87 h per person is placed on ages 5-17 and comes to about 330 h per school-age child, which is a third of the 12-17 total. The 60% (range 50-70%) is my recall of the K-12 share of US education spending and is **unverified**, because no source is on disk. Health weights (0.25 for ages 5-17) are likewise from recalled CMS age tables, unverified.
4. **The 0.80 median factor is applied to adults and children alike.** A median adult may have fewer children than a mean adult. If so, (b) is smaller for the median adult than 212 h. The factor itself is Track 1's assumption, and [`../median-lifestyle/MIDDLE_FIFTH.md`](../median-lifestyle/MIDDLE_FIFTH.md) measures 0.86 and did not recompute the anchor.
5. **Population constants are the script's, not Census's.** 335 M people and 259 M adults give 76 M children. The age bands use equal cohort size over 5, 7 and 6 years, unverified. The 259 M may be low, which would make the child count too high.
6. **Basis.** Category hours are per person of all payers, from EXIOBASE and the essentials work (1,398 h), and the anchor rests on the BLS ERM plus imports. The shares are carried onto 1,380 h on the assumption that both bases divide alike among ages.
7. **The 1,380 h anchor is per adult.** It is not a child-inclusive per-person figure. The all-ages per-person figure is about 1,276 to 1,398 h depending on method (see `essentials-basket/RESULTS.md`, limits).
8. **The care boundary.** "Health and social care" includes childcare in the national accounts. Whether a network lists childcare as essential care (which adds no debit to the child, §4.5) changes (b)'s health part, and this run does not remove it.

## 5. Command and seed

```
python 06-simulation/child-consumption/child_split.py --test
python 06-simulation/child-consumption/child_split.py     # seed 20261218, 20,000 draws
```

Reads only `06-simulation/essentials-basket/essentials_result.json`. Writes nothing but `RUN.txt`. Runtime under 20 s.
