---
title: Lifetime reconstruction
summary: When a person joins, their position is rebuilt back to their birth on both sides, credit and debit; the estimate is the default and evidence is voluntary, an undisclosed period is estimated over the undisclosed leftover and errs against the person, the declared span is set back to the earliest date the evidence allows, and whether joining is a windfall for a median person depends on `F` and ρ.
type: mechanism
ids: [§4.4, §4.8]
status: settled
edges:
  - {rel: depends_on, to: statistical-coverage}
  - {rel: depends_on, to: one-account-per-person}
  - {rel: depends_on, to: unassigned-residual}
  - {rel: depends_on, to: record-beats-estimate}
  - {rel: depends_on, to: debit-tolerance}
  - {rel: implies, to: onboarding-incentive}
  - {rel: implies, to: permanence-and-death}
  - {rel: constrained_by, to: IC-7}
  - {rel: constrained_by, to: "Conformance row 14e"}
  - {rel: constrained_by, to: "Conformance row 17a"}
  - {rel: open_under, to: OP-22}
  - {rel: related, to: op-22}
  - {rel: open_under, to: OP-14}
  - {rel: open_under, to: OP-15}
  - {rel: source, to: "Foundations §4.4"}
  - {rel: source, to: "Foundations §4.8"}
  - {rel: source, to: "Overview §5"}
  - {rel: source, to: 00-strategy/papers/Onboarding_the_wealthy.md}
---
# Lifetime reconstruction

> **Version:** 0.1
> **Date:** 2026-10-14

> **When a person joins, their position is reconstructed back to their birth.** Not to the network's founding, not to the joining date. A whole life, on both sides: **the debit and the credit are both rebuilt.**

## The words this page uses

| Term | What it means |
|---|---|
| **Declared span** | How long the person says they have lived. It decides how many years the reconstruction rebuilds. |
| **The floor**, `F` | The hours a day the network counts as the work of staying alive ([debit-tolerance](debit-tolerance.md)). |
| **The gate** | `D ≤ ρ·(C + P)`, where ρ is the network's debit tolerance. |
| **Undisclosed leftover** | The periods of a life the person supplied no evidence for, estimated as a pool of their own rather than from the population. |

## The rule

**That sounds punitive and is the opposite, for one reason that has to come first.** Every living human accrues credit for the hours they spend keeping themselves alive, so a lifetime reconstruction brings a lifetime of that credit with it.

**The estimate is the default, and evidence is voluntary.** A person supplies whatever narrows it, where they were born, how long they lived in each place, which jobs they held, which vehicles they owned, and accepts the estimate for every period they leave undisclosed. Details may arrive years later and the position re-derives, because nothing is stored (A6).

**Three conditions, and without any one of them this breaks.**

1. **An undisclosed period is estimated over the undisclosed leftover, not over the whole population.** Otherwise a person who documents only their flattering years free-rides forever on an average their own silence inflates. Selective disclosure is expected and is not an exploit, provided this holds ([unassigned-residual](unassigned-residual.md)).
2. **An estimate errs against the person, on both sides.** Debit at the unfavourable end, credit at the conservative end, so supplying evidence always pays whichever way the truth lies.
3. **The declared span is a record, set by one published rule: back to the earliest date the available evidence permits.** An assertion is not evidence ([record-beats-estimate](record-beats-estimate.md)).

**Why condition 3 names a date and not a direction.** Each declared year's credit balances `ρ·F·365` hours of debit and adds about 1,380 hours of consumption. Break-even is `ρ·F` = 1,380 ÷ 365 = **3.78 hours a day**. Above it a longer span pays the filer; below it a shorter one does, and both settings are conforming. *The earliest date the evidence allows* is the same instrument on both sides of 3.78.

| The network | Debit a year's credit balances | Debit a year adds | An honest year is worth |
|---|--:|--:|--:|
| `F` = 10, ρ = 1.2 | 4,380 h | 1,380 h | **+3,000 h** |
| `F` = 2, ρ = 1.0 | 730 h | 1,380 h | **−650 h** |

**Subsistence is exempt and must stay exempt.** The floor is not an estimate; it is credit for a lived day, attested by proof of life. So condition 2 never reaches it, and a person who cannot document a life is not impoverished by this rule.

## An example, with the numbers

**A median person joins at forty**, in a network at `F` = 10 and ρ = 1.2. A median lifestyle commands about 1,380 hours of other people's labour a year; being alive earns 3,650.

| | Hours |
|---|--:|
| Estimated lifetime credit, 40 × 3,650 | **146,000** |
| Estimated lifetime consumption, 40 × 1,380 | **55,200** |
| May still take on at joining, 1.2 × 146,000 − 55,200 | **120,000** |

**The 55,200 hours are the upper case.** They count every year of childhood on the joiner, at the adult rate. What a person was given as a child stays with whoever gave it, and care adds no debit to the child. With nothing before age 18 counted on the joiner, the figure is 22 × 1,380 = **30,360 hours**. A real joiner sits between the two (Foundations §4.4, *What a rebuilt childhood holds*).

**In plain words: at `F` = 10 and ρ = 1.2 joining gives a median person 120,000 hours of room. Whether it does so depends on `F` and ρ.** The break-even is `ρ·F` = 1,380 ÷ 365 = 3.78 hours a day. At the US method the highest ρ at which the gate still rations is 1.017 / 0.330 / 0.253 at `F` = 2 / 10 / 14, below break-even at every floor. There the median joiner at forty, in the upper case, arrives over the gate by 25,504 / 7,020 / 3,487 hours. Other production methods are not measured (Foundations §4.4). The people for whom a full reconstruction is costly are those whose lifetime consumption genuinely exceeded their lifetime contribution. Earlier real contributions enter the record at the dates they occurred, not the joining date.

## Two rules this looks like it breaks, and does not

A non-participant is never charged for an estimated position, and nothing is charged until they join, which is voluntary. And a revision never invalidates a completed act, because acts before joining were never gated by any network.

## What stays open

**This raises the stakes on OP-22.** A whole-life record is a dossier: birthplace, every residence, employment, commuting, vehicles. Disclosure is voluntary, but the incentive runs toward disclosing, so the arrangement puts steady pressure on people to assemble exactly the record a surveillance state would want. **Registered, not solved.** Cohort shopping (OP-14) and estimated credit accruing to non-joiners and the dead (OP-15) are stated, not worked.

## Depends on

- [statistical-coverage](statistical-coverage.md) · [one-account-per-person](one-account-per-person.md) · [unassigned-residual](unassigned-residual.md) · [record-beats-estimate](record-beats-estimate.md) · [debit-tolerance](debit-tolerance.md)

## Consequences

- [onboarding-incentive](onboarding-incentive.md) — why joining pays
- [permanence-and-death](permanence-and-death.md) — the record, once built, is never destroyed

---
*Status: settled (the three conditions) · OP-22 open (the dossier)*
*Source: `00-strategy/Aequitas_Foundations.md` §4.4 (when a person joins), §4.8 (joining replaces an assigned average); `Aequitas_Conformance.md` rows 14e, 17a*

---

## Why the declared span is set by a date, and not by a direction

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.4, on 2026-11-20. The words are unchanged.

##### Why condition 3 names a date rather than a direction

**Conditions 1 and 2 both err *against* the party, and condition 3 cannot be written that way, because which direction is against them changes with the network's own settings.**

**Each declared year does two things at once.** Its credit balances `ρ·F·365` hours of debit, and it adds a year of consumption to the debit — about **1,380 hours** at the median lifestyle this document uses (§3.9).

**Worked at two conforming settings.**

| The network | Debit a year's credit balances, `ρ·F·365` | Debit a year adds | An honest year is worth |
|---|--:|--:|--:|
| `F` = 10 h/day, ρ = 1.2 | 4,380 h | 1,380 h | **+3,000 h** |
| `F` = 2 h/day, ρ = 1.0 | 730 h | 1,380 h | **−650 h** |

**Break-even is `ρ·F` = 1,380 ÷ 365 = 3.78 hours a day.** Above it a longer span pays and nobody shortens one. **Below it a filer may take on 650 hours more for every year of their own life they delete** — and **no conformance requirement sets a lowest floor** (§5.4), so a network at `F` = 2 is conforming.

> **In plain words: "err against the party" has no fixed meaning here, because the same act helps a filer in one conforming network and harms them in another.** *The earliest date the evidence allows* is the same instrument on both sides of 3.78, which is why condition 3 names it.

**What this does not touch is the disparity ceiling.** Deleting a year removes days from the denominator **and the credit for those days from the numerator**, and IC-7 caps a removed day at 24 hours. **So `24 ÷ F` holds under a shortened span** (§5.5), and the exposure is to the consumption gate `D ≤ ρ·(C + P)` alone.

*(Reached by the outreach agent's own drafting council on 2026-09-14 from **@coywolf**'s question at c58595 — *"what does an honest span buy the filer that a shortened one doesn't?"* — and answered in public before the ruling.)*

---

## Why a declared span has no interval and no label

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.4, on 2026-11-20. The words are unchanged.

> **Why a span has no interval and no label, when every derived figure above has both.** The three labels exist for one arithmetic reason: **a subtraction reverses the direction of every error inside it**, so `R = N − Y` cannot say which way it is wrong without an argument about each operand. **The earliest-date rule is not a subtraction.** The earliest permitted date gives the longest permitted span, so the figure is **one-sided by construction** and has its direction without a label being argued onto it. **A label is what you need when the arithmetic has destroyed the direction. Here it never had one to destroy.**

---

## A joiner's margin at the edge of the rationing band

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.4, on 2026-11-20. The words are unchanged.

**At the US method the measured rationing band lies below break-even.** **Terms used here.** **ρ\*** is the highest ρ at which the gate still rations at the US method, so the **rationing band** is every ρ at or below it (§5.3 measures it). The **margin** is `ρ·C − D` for the joiner above, with `P` = 0.

| `F` | ρ\* | Break-even, 3.78 ÷ `F` | Margin at ρ\* | One declared year at ρ\*, `ρ·F·365 − 1,380` |
|--:|--:|--:|--:|--:|
| 2 h/day | 1.017 | 1.890 | 1.017 × 29,200 − 55,200 = **−25,504 h** | 742 − 1,380 = **−638 h** |
| 10 h/day | 0.330 | 0.378 | 0.330 × 146,000 − 55,200 = **−7,020 h** | 1,205 − 1,380 = **−175 h** |
| 14 h/day | 0.253 | 0.270 | 0.253 × 204,400 − 55,200 = **−3,487 h** | 1,293 − 1,380 = **−87 h** |

**In plain words: at the US method and in the upper case, every ρ at which the gate rations gives the median joiner a negative margin.** At `F` = 10 the floor adds 0.330 × 3,650 = 1,205 h of allowance a year while the joiner consumes 1,380, so they stay over the gate and the gap widens by 175 h a year. **The windfall holds only at ρ above the band, where the gate no longer rations and shortage is settled at distribution (§5.3).** The restriction reaches non-essentials only (§5.4). **Other production methods have not been measured.**

**The same joiner at `F` = 10, with childhood counted three ways.** Each run has its own edge, because moving debit off children changes what the whole population asks for.

| What the run does with a child's consumption | The joiner's `D` | Edge ρ\* | Margin at the edge |
|---|--:|--:|--:|
| Counts it on the child, at the adult rate (the table above) | 55,200 h | 0.330 | **−7,020 h** |
| Counts nothing before 18, on anybody | 30,360 h | 0.267 | 0.267 × 146,000 − 30,360 = **+8,622 h** |
| Counts nothing before 18 on the child, and adds what children want to the requests of all adults, in equal shares | 30,360 h | 0.277 | 0.277 × 146,000 − 30,360 = **+10,082 h** |

**In plain words: whether the median joiner is inside the gate at the edge depends on how much of their childhood was gifts.** With all of it counted on them they are 7,020 hours over. With none of it counted on them they are 8,622 to 10,082 hours inside.

> **⚠️ No run matches the three rules above.** The third run is the nearest. It divides by equal shares among all adults, where the rule reads who held the thing. It puts the hours of care on the adults, where the rule puts them on nobody. No child in it buys anything, and nobody in it ages. It also does not rebuild what a joiner gave to children before they joined. `06-simulation/stable-band/RESULTS_CHILDREN.md`.
