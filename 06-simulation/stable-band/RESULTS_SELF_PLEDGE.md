# Self-pledge race on the κ-tied ledger — result

> **Version:** 0.1
> **Date:** 2026-12-20

> **Run:** `python 06-simulation/stable-band/self_pledge_race.py --sens --out 06-simulation/stable-band/SELF_PLEDGE_RUN.txt` (run from inside `06-simulation/stable-band/`) · **Self-tests:** `python self_pledge_race.py --test`, 7 pass
> **Transcript:** [`SELF_PLEDGE_RUN.txt`](SELF_PLEDGE_RUN.txt) · **Declared before running:** [`SELF_PLEDGE_DECLARED.md`](SELF_PLEDGE_DECLARED.md)
> **Request:** `sr-20261107-self-pledge-race-on-the-kappa-tied-ledger-of` · **Seed:** population 7, age seeds 11 and 12. No random draw in the race itself.

## 1. The question

> Self-pledge race on the kappa-tied ledger of pledge_band_kappa.py (F = 2, 10, 14, demand 1,380 h/yr, capacity 56,446). New arm D: at each round, only people the gate binds self-pledge the backing they need to carry their demand, capped at their own pledge budget; the network then republishes rho at the capacity edge; repeat to a fixed point. Report final pledge density p, final rho, the allowance of a person with P = 0 against the broad basket (826-965 h/yr), and the share of budget the bottom credit decile has left to direct. Report whether it converges and in how many rounds. Declare outcomes before running.

**Terms.** `p` = ΣP ÷ ΣC at period 100 (backing over earned credit). **Allowance of a P = 0 person** = ρ × F × 365 h/yr. **Budget left** = (C − P) ÷ C, where C is earned credit, which is the pledge budget (§4.6), and P is the backing a person pledged to themself. Capacity R_max = 56,446 real units. Wants = 66,407. 60,000 people. κ = 3.7808, so a year of demand is 1,380 h.

## 2. Declared before running, and what happened

Level cells are marked **L**. The main arm is the cap = 1 arm (pledge budget = all earned credit).

| # | Kind | Declared | Result | |
|---|---|---|---|---|
| D1 | **L** | F = 10: final ρ in [0.18, 0.26] | **0.1652** | **FAILED.** Below the band, 0.0002 above the entailed floor 0.165 |
| D2 | **L** | F = 10: final p in [0.30, 0.80] | **0.672** | Held |
| D3 | **L** | F = 10: P = 0 allowance below 826 h/yr | **603 h/yr** | Held |
| D4 | Relation | Converges in ≤ 30 rounds at all three F | 11, 11, 12 rounds | Held |
| D5 | Relation | Bottom decile has a smaller share of budget left than the top | F = 10: 0.24 against 0.41 | Held, all three F |
| D6 | Relation | p at F = 2 above p at F = 10 | 0.438 against 0.672 | **FAILED.** The direction was wrong |

**Against the author's public cells (F = 10):** final p = 0.672. That is above 0.46, so **outside both** public cells ("below 0.25 loses for me" and "0.25–0.46 is my prior").

## 3. The numbers (cap = 1, main arm; two age seeds agree to the third decimal)

| F | Start ρ₀ (p = 0 edge) | Entailed floor ρ₀/2 | **Final ρ** | Rounds | **Final p, period 100** | p, period 1 | Peak admitted ÷ R | P = 0 allowance h/yr | Broad basket 826–965 |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
| 2 | 1.017 | 0.509 | **0.5093** | 11 | **0.438** | 0.999 | 56,467 ÷ 56,446 | 372 | below |
| 10 | 0.330 | 0.165 | **0.1652** | 11 | **0.672** | 1.000 | 56,447 ÷ 56,446 | 603 | below |
| 14 | 0.253 | 0.126 | **0.1262** | 12 | **0.690** | 0.999 | 56,405 ÷ 56,446 | 645 | below |

**Reading it.** At F = 10 the published ρ falls from 0.330 to 0.165 in 11 rounds, which is the floor that `P ≤ C` forces. Nearly everyone is bound (58,411 of 60,000 in the first period of round 1; 59,973 ever backed at the end). At period 1 people pledge essentially all of their credit (p = 1.000). By period 100 the share is 0.672, because credit keeps accruing and a bound person only tops up to cover their own request.

Round-by-round path at F = 10, age seed 11 (ρ, p at period 100): 0.330 / 0.130 → 0.253 / 0.318 → 0.211 / 0.476 → 0.189 / 0.580 → 0.178 / 0.621 → … → 0.1652 / 0.671. The decline is monotone and each step is roughly half the one before (0.077, 0.042, 0.023, 0.010, 0.006 …).

**Absolute budget left to direct, per person at period 100 (F = 10):**

| | Earned credit C | Budget left, C − P | Share left |
|---|--:|--:|--:|
| Bottom decile by C (6,000 people) | 427,546 h | 100,986 h | 0.236 |
| Top decile by C | 924,119 h | 383,470 h | 0.415 |
| Everyone | 659,870 h | 216,387 h | 0.328 |

By credit rate (F + hours worked a day, which removes the age effect), the bottom decile has 0.159 of its budget left and the top has 0.496. At F = 2 the bottom decile by C has **0.062** left (6,149 h of 98,522 h). At F = 14 it has 0.272.

### 3.1 Sensitivity: the pledge budget capped at half of earned credit

This is not a declared outcome. It was run to see how much the answer rests on the cap.

| F | Final ρ | Final p | Rounds | P = 0 allowance h/yr | Basket 826–965 | Bottom decile budget left |
|--:|--:|--:|--:|--:|---|--:|
| 2 | 0.678 | 0.196 | 8 | 495 | below | 0.54 |
| 10 | 0.220 | 0.303 | 8 | 803 | below, by 23 h | 0.65 |
| 14 | 0.168 | 0.311 | 8 | 860 | **inside** | 0.67 |

With half the budget available, p at F = 10 falls inside the author's 0.25–0.46 cell. The result therefore depends on how much of the earned credit a person may pledge to themself. Foundations 4.6 says a pledge budget is lifetime earned credit and gives no separate cap on self-pledging, so cap = 1 is the reading of the text.

## 4. What this does not show

1. **It does not show that people would behave this way.** The model has every bound person pledge the exact amount they need, every period, at no cost and with no hesitation. A real person who pledges their own hours to themself gives up the chance to pledge them to anyone else. The model has no value on that choice.
2. **The floor ρ₀/2 is forced by `P ≤ C`, so the fixed-point ρ cannot say much by itself.** At F = 10 the result sits within 0.0002 of the floor. What the race adds is the speed (11 rounds) and the pledge density p that accompanies it (0.672), and the P = 0 allowance (603 h/yr). It does not add a surprising ρ.
3. **Demand is fixed.** Everyone asks for 1,380 h/yr × their want, whatever ρ is and whatever they pledged. People who face a lower ρ or who spend their budget on themselves might ask for less. Admitted demand is held to R_max by the network's choice of ρ, and nothing else.
4. **The rounds are steps of a calculation, not years.** Each round starts again from the joining state. A real network that lowers ρ would meet people who had already pledged, and who had already consumed under the old ρ. Backing that is already pledged cannot be taken back (A3), and this model does not run that history.
5. **The deciles are confounded by age.** Everyone joins on day one with credit rebuilt back to birth (§4.4), so credit at period 100 depends on age at joining. The bottom decile by C is mostly people who joined as children. The credit-rate decile removes that, and gives 0.159 against 0.496 at F = 10.
6. **P = 0 people in this model are rare.** At F = 10, 59,973 of 60,000 people end with some backing. The allowance of "a person with P = 0" is a figure for a person who is not in the population at the fixed point. It shows what the published ρ gives to a person who did not or could not pledge, for example a child or a person who joined later.
7. **One population, one capacity share.** The population has seed 7 only, and R_max is 0.85 × wants. A different capacity share moves ρ₀ and the whole race.
8. **The self-pledge fault in §4.6 is not tested.** The model does not give anyone a way to fake credit so as to widen their own budget (the pair-service case in §4.6). It takes earned credit as true.

## 5. Command and seed

```
cd 06-simulation/stable-band
python self_pledge_race.py --test
python self_pledge_race.py --sens --out SELF_PLEDGE_RUN.txt
```

Population seed 7 (`stable_band.RNG_SEED`), N = 60,000, age seeds 11 and 12, M = 100 periods, convergence when ρ and p each move by less than 0.001. Run time about 3 minutes. New files: under 1 MB.
