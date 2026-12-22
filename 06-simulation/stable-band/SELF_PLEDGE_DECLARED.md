# Self-pledge race — declared before running

> **Date:** 2026-12-20 · **Request:** `sr-20261107-self-pledge-race-on-the-kappa-tied-ledger-of`
> **Written before the first run of `self_pledge_race.py`.**

## The model (inputs fixed in advance)

- **Ledger:** the κ-tied cumulative ledger of `pledge_band_kappa.py`. Population 60,000, seed 7. κ = 3.7808, so a year of demand is 1,380 h. Capacity R_max = 56,446 real units. Wants total 66,407. Ages from age seeds 11 and 12. Everyone joins on day one. M = 100 yearly periods. Past debit 1,380 h/yr × age. Joining credit F × 365 × age. F = 2, 10, 14.
- **Arm D, one round.** The network publishes ρ_r. Each period: credit accrues. Then every person whom the gate binds (room < request) pledges to themself the backing they need: `P_needed = (D + request)/ρ_r − C`. It is capped at their own pledge budget, which is their earned credit `C` so far. So `P ≤ C` for everyone. Backing only rises inside a path (A3). People the gate does not bind pledge nothing.
- **Network step.** From the `P` schedule that round r produced, the network finds the highest ρ at which the path still rations (admitted ≤ R_max in every period). That is ρ_{r+1}. It is held with `P` frozen.
- **Start:** ρ_0 = the p = 0 cumulative edge (F = 2: 1.017, F = 10: 0.330, F = 14: 0.253).
- **Converged** when ρ changes by less than 0.001 and final p changes by less than 0.001 between rounds.
- **Reported:** final p = ΣP/ΣC at period 100 (also period 1). Final ρ. Rounds to converge. Allowance of a P = 0 person = ρ × F × 365 h/yr, against the broad basket 826–965 h/yr. The share of pledge budget the bottom credit decile (by C at period 100) has left, = Σ(C − P)/ΣC inside that decile.
- **Assumptions declared, not measured:** (1) the pledge budget is all earned credit, including the baseline credit and the credit rebuilt for a joiner's past. (2) Self-pledging costs nothing and needs no consent from anyone else (Foundations 4.6: a pledge may name the pledger). (3) Each round is a fresh run of the same world, so rounds are steps of a calculation, not calendar years. (4) Demand does not change when people pledge.

## Entailed, so not a test

Because `P ≤ C` for every person, the gate is at most ρ·2·C. So the final ρ can never fall below ρ\*/2 (F = 2: 0.509, F = 10: 0.165, F = 14: 0.126). A result at that floor would only say "everyone pledged everything". This is a self-test of the code. It is **not** a declared outcome.

## Declared outcomes

| # | Kind | Declared | What it would mean if wrong |
|---|---|---|---|
| D1 | **Level** | F = 10: final ρ in [0.18, 0.26] | Above: self-pledging barely moves the edge. Below 0.18: it nearly reaches the entailed floor 0.165 |
| D2 | **Level** | F = 10: final p (period 100) in [0.30, 0.80] | Below 0.30 is the author's losing cell, "p < 0.25" if under 0.25. Above 0.80: almost all budget is spent on oneself |
| D3 | **Level** | F = 10: allowance of a P = 0 person, ρ × 3,650, **below 826 h/yr** (the bottom of the broad basket) | If at or above 826: a person with no backing can still afford the broad basket |
| D4 | Relation | Converges at all three F in 30 rounds or fewer | Oscillation or a slow tail would mean the race has no stable end |
| D5 | Relation | Bottom-decile share of budget left is lower than the top decile's | If not: self-pledging is not a burden on the poorest |
| D6 | Relation | Final p at F = 2 is higher than at F = 10 | At F = 2 a floor-only person has 730 h/yr of credit against 1,380 h of demand, so more people are bound |

## Reading the author's public cells

- Final p below 0.25 (at F = 10): the author's cell "loses for me".
- Final p 0.25–0.46: the author's stated prior.
- Final p above 0.46: outside both public cells. I will say so and not force it into one.
