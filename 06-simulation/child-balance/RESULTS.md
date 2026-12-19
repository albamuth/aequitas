# Single-parent and two-adult yearly balance, child under 14

> **Version:** 0.1
> **Date:** 2026-12-19

**Script:** [`child_balance.py`](child_balance.py) · 7 self-tests pass · outcomes declared first in [`DECLARED_BEFORE_RUN.md`](DECLARED_BEFORE_RUN.md)
**Builds on:** [`../child-consumption/child_split.py`](../child-consumption/child_split.py) (care and schooling shares), [`../scenario-suite/q1b_deployable_labour.py`](../scenario-suite/q1b_deployable_labour.py) (work-year cap), [`../../02-research/Data_atus-childcare-by-age-of-youngest-child.md`](../../02-research/Data_atus-childcare-by-age-of-youngest-child.md) (time use).

## 1. The question

> Single-parent and two-adult yearly balance for a child under 14 at F = 2, 10, 14 (US method, kappa 1,380 h per adult), with all three effects counted separately. (1) DEBIT: of the 0.3 OECD-modified weight (Pledges.md 13.1: 552 h/yr two-adult, 414 h/yr one-adult), the share that is purchased care and schooling, by age band 0-4, 5-11, 12-13, with its source; that share debits nobody (ruling 7, Foundations 4.5); report the debit that remains. (2) CREDIT: home childcare hours per day by age band from a time-use source (ATUS), credited one hour per hour, inside IC-7's 24-hour cap after the floor F; do NOT add them to the 552 h. (3) HOURS: the childcare hours daycare and school take off the parent, and what that does to deployable hours. Report each effect as its own column, then the single parent's net shortfall or surplus at the top of the band. If the time-use table is not on disk, say Blocked and name the table.

## 2. Outcomes declared before running

| # | Kind | Statement | Result |
|---|---|---|---|
| L1 | Level | Care+schooling share 20-60% at 0-4, 40-70% at 5-11 and 12-13, never 80% | **Failed in part.** 0-4: 35% ✓. 5-11: 41% ✓. **12-13: 30%, below 40%** ✗. Never 80% ✓ |
| L2 | Level | Debit removed 80-300 h of 414 h | **Held.** 124 to 172 h central, 102 to 198 h across the 5-95% range |
| L3 | Level | Home-care credit 900-1,500 h (under 6), 290-440 h (6-13) | **Held.** 1,493 h and 434 h (couple's rate); 934 h and 296 h (woman's rate) |
| L4 | Level | Hours effect > 0 at F = 14, = 0 at F = 2 and 10 | **Held for the 0-4 band only.** 125 h at F = 14, 0-4. For 5-11 and 12-13 it is 0 h (9 h at the 2,080 cap) |
| C1 | Change | No-work, child under 6: surplus at F = 10 and 14, shortfall at F = 2 | **Failed.** At F = 2 it is a surplus (+613 h); at F = 10 +50 h and F = 14 +23 h. On the woman's rate alone it is +45, -134 and -118 |
| C2 | Change | Moving the care share across its range moves net < 300 h | **Held.** 79 h at 0-4, 50 h at 5-11, 38 h at 12-13 |

## 3. The numbers

All figures are hours a year. Top of the band means ρ = ρ*(F): 1.017, 0.330, 0.253 (Foundations §5.3). Net = ρ × (C + P) − D with P = 0.

### 3a. Effect (1): the care-and-schooling share of the 0.3 weight

| Band | Care + schooling | 5-95% | Schooling alone | Health and care alone |
|---|--:|--:|--:|--:|
| 0-4 | 35% | 25-44% | 8% | 28% |
| 5-11 | 41% | 36-48% | 33% | 9% |
| 12-13 (the 12-17 row) | 30% | 26-35% | 24% | 6% |

| Band | Debit removed, one adult (of 414 h) | Left | Two adults (of 552 h) | Left |
|---|--:|--:|--:|--:|
| 0-4 | 147 [102-181] | 267 | 196 [136-242] | 356 |
| 5-11 | 172 [148-198] | 242 | 229 [197-264] | 323 |
| 12-13 | 124 [106-144] | 290 | 166 [141-192] | 386 |

The share is the **category-specific** scale of `child_split.py`, then applied to the 0.3 weight. "Health and care" in the national accounts includes medical care and childcare together, so the share is an upper reading. The schooling-only share is the lower reading (8%, 33%, 24%).

### 3b. Effect (2): home childcare hours credited (ATUS Table 8A)

Hours a day per adult are 2.08 for a youngest child under 6 (men 1.53, women 2.56) and 0.61 for 6-17 (men 0.38, women 0.81).

| Band (ATUS band used) | A couple, h/yr | A lone parent at the woman's rate, h/yr | Credit as debit limit at ρ*: F = 2 / 10 / 14 (couple's rate) |
|---|--:|--:|---|
| 0-4 (under 6) | 1,493 | 934 | 1,518 / 493 / 378 |
| 5-11 and 12-13 (6-17) | 434 | 296 | 442 / 143 / 110 |

Credited hours per adult-day, the floor included, with care and work: single parent 8.0 to 22.9 h, two adults 7.4 to 20.8 h. None is over 24 (IC-7).

### 3c. Effect (3): hours taken off the parent

Assumed, with no source on disk: school 6.5 h × 180 days = 1,170 h a year for ages 5-13; daycare 1,800 h × an enrolment of 0.5 (range 0-0.8) = 900 h for ages 0-4. Work-year cap 1,750 h (1,600-2,080).

| Single parent, F | Work without school or daycare | Work with it | Effect in debit-limit hours |
|---|---|---|--:|
| 2 and 10, any band | 1,750 | 1,750 | **0** |
| 14, 0-4 | 1,257 | 1,750 | **+125** (87 to 208 across caps) |
| 14, 5-11 and 12-13 | 1,750 | 1,750 | 0 (9 at the 2,080 cap) |

The cap binds because the parent's free day is (24 − F) × 365: 8,030 h at F = 2, 5,110 h at F = 10, 3,650 h at F = 14. Only at F = 14 does a child under 5 take enough of it to push the parent below 1,750 h.

### 3d. The net, each effect in its own column (central share, enrolment 0.5, work cap 1,750)

**Single parent**

| F | Band | Baseline | (1) Debit | (2) Credit | (3) Hours | **Net** | Range of net |
|--:|---|--:|--:|--:|--:|--:|---|
| 2 | 0-4 | 728 | +147 | +1,518 | 0 | **+2,393** | 1,628 to 2,763 |
| 2 | 5-11 | 728 | +172 | +442 | 0 | **+1,342** | 1,024 to 1,704 |
| 2 | 12-13 | 728 | +124 | +442 | 0 | **+1,294** | 982 to 1,649 |
| 10 | 0-4 | −12 | +147 | +493 | 0 | **+627** | 349 to 771 |
| 10 | 5-11 | −12 | +172 | +143 | 0 | **+303** | 184 to 438 |
| 10 | 12-13 | −12 | +124 | +143 | 0 | **+255** | 142 to 384 |
| 14 | 0-4 | −183 | +147 | +378 | +125 | **+466** | 242 to 584 |
| 14 | 5-11 | −58 | +172 | +110 | 0 | **+223** | 126 to 333 |
| 14 | 12-13 | −58 | +124 | +110 | 0 | **+176** | 84 to 279 |

Baseline = ρ* × (floor + work with nothing taken off the parent) − (1,380 + 414). It includes the parent's paid work of 1,750 h. The range column runs over the care share (5th and 95th percentile), the credit rate (woman or couple), the work cap (1,600 / 1,750 / 2,080) and enrolment (0 / 0.5 / 0.8).

**Two adults** (D = 2 × 1,380 + 552; work cap 1,750 each): net is +3,446 / 2,403 / 2,340 at F = 2, +940 / 624 / 561 at F = 10 and +732 / 498 / 435 at F = 14, for the three bands. Hours effect is 0 everywhere.

### 3e. The same single parent with no paid work (floor plus home-care credit only)

| F | Band | Net, couple's care rate | Net, woman's rate | Care share that makes net 0 |
|--:|---|--:|--:|---|
| 2 | 0-4 | +613 | +45 | not needed |
| 2 | 5-11, 12-13 | −438, −486 | −579, −627 | none, even at 100% |
| 10 | 0-4 | +50 | −134 | 23% |
| 10 | 5-11, 12-13 | −274, −322 | −320, −368 | none, even at 100% |
| 14 | 0-4 | +23 | −118 | 30% |
| 14 | 5-11, 12-13 | −219, −267 | −255, −302 | 95% |

With paid work counted, the care share needed is 0% in every cell: the single parent is already in surplus.

## 4. What this does not show

1. **The three-band time-use table is not on disk, so part of the request is Blocked.** The note holds ATUS Table 8A in two bands only (youngest child under 6, and 6-17), for **2025**, not 2023, fetched through a summarising tool that warned its column labels may be misaligned. 5-11 and 12-13 share one figure (0.61 h a day), which is too high for a 12-13-year-old and too low for a 6-year-old. Single parents are not split out. The 2023 microdata or IPUMS ATUS is the missing table.
2. **The care-and-schooling share is entailed by assumed weights.** It comes from `child_split.py`, whose child weights are not measured on disk (that run's own "does not show" 1 and 2). The only measured input is the adult category hours. The spread of 25-44% at 0-4 is the spread of my own ranges. A different scale gives a different share, and the OECD-modified scale has no category split at all.
3. **Daycare and school hours are assumed.** 1,170 h of school, 900 h of daycare and the 1,750 h work cap are my numbers or q1b's bands. No enrolment table is on disk. The hours effect is zero except at F = 14 for ages 0-4, and it is zero because of the cap I chose, not because of data.
4. **ATUS counts primary activity only**, so the credited care is a floor (care while doing something else is left out). It also counts care by every adult in a household with a child, not only parents.
5. **Net uses baseline work of 1,750 h at ρ*.** That is 1,750 × ρ* = 1,780 / 578 / 443 h of debit limit. It makes the single parent look well off at every F. The no-work table (3e) is the harder reading, and there the result flips by age band and by whose care rate is used.
6. **Care that parent credit does not cover.** The 0.3 weight is built from household spending. This run takes 552 h and 414 h as given and takes the share off them. It does not check that 414 h = 0.3 × 1,380 and 552 h = 0.3 × 1,840 agree: they use different adult bases (1,380 and 1,840 h per adult-equivalent).
7. **I could not reproduce the post's thresholds** (54% at F = 2, 80-81% at F = 10 and 14). The request does not state the balance they come from. On this run's balance, no share is needed with paid work, and without it the share is 23-30% for ages 0-4 at F = 10 and 14, 95% for ages 5-13 at F = 14, and unreachable for ages 5-13 at F = 2 and 10. The post's balance and this one are different, and the post's must be compared with this one line by line before either is quoted.
8. **The care credit is assumed to be new credit.** Pledges.md 13.1 says nobody has measured the substitution rate, and this run did not either.

## 5. Command and seed

```
python 06-simulation/child-balance/child_balance.py --test
python 06-simulation/child-balance/child_balance.py      # seed 20261219, 20,000 draws, under 30 s
```

Reads `06-simulation/child-consumption/child_split.py` and `06-simulation/essentials-basket/essentials_result.json`. Writes nothing.
