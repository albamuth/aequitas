# Joint production — the worked detail

> **Version:** 0.1
> **Date:** 2026-11-20
> **What this is:** the worked detail of joint production that was in the body of Foundations until version 0.81. The rule itself is in Foundations §3.8: a joint process's cost is not divided, and every co-product carries the whole cost against its own output mass.
> **How to read it:** each block is word for word as it stood in Foundations 0.81. Its section references (§) are the numbers of version 0.81: old §3.4a is §3.8, old §3.2b is §3.4, old §3.3 is §3.6. The whole map is in [`../Aequitas_Foundations_CHANGELOG.md`](../Aequitas_Foundations_CHANGELOG.md), entry v1.0.

| Block | What it holds |
|---|---|
| What remains open | The instrument at a plant's boundary, and the convention inside the input-output tables |
| Yield, and why it left the ban | Why a smaller output reads dearer for each kilogram |
| What stops a producer understating | The measured tests of a false step-passage claim |
| The records this needs, and what a re-weighting pass costs | The benchmark of a re-weighting pass against a record check |
| Why the largest fraction, and no other rule | The derivation for a holding with parts of several co-products |
| What this rule needs, and what the withdrawn one needed | A comparison table |
| Why the previous rule was withdrawn | The method-spread run, with 36 methods |
| The steer, as section 2.5 worked it | A second steer example, with other digits |

---

## What remains open

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

#### What remains open

**Whether an independent instrument can sit at a plant's boundaries.** *What stops a producer understating*, above, measures what such a meter would catch. **It does not show that one can exist**, or who would own it. That is the instrument-trust limit of §4.3, and a verification question rather than an accounting one. The run also modelled one lie at a time, checked through mass only, with illustrative steer digits and a declared refinery passage table.

**The calibrated figures do not move under this rule, and one upstream convention is unaudited.** The **1,380 h/yr** median-lifestyle anchor (§3.5) and the clearing rate ρ\* (§5.5.7) were recomputed under this rule on 2026-09-05, and **neither moves**, because the measurement works at industry resolution and never divided a process among its outputs (`06-simulation/median-lifestyle/ANCHOR_UNDER_NO_DIVISION.md`). That recompute tested the division rule, not the unit of the sweep's cost term; ρ\*'s level is §5.5.7's, **0.33 at `F` = 10**, measured with demand tied to the anchor.

**The input-output tables behind the anchor carry a convention of their own.** BEA (the US Bureau of Economic Analysis) moves **secondary products**, such as a sawmill's wood chips or a dairy's hides, out of the industry that made them, under an assumption BEA chose. **That makes it a cost constant this project did not audit and cannot re-run**, so under §3.3a requirement 5 the anchor is a dated reading with an unreviewed upstream convention in it. **How far a defensible change in that assumption moves 1,380 h/yr is not measured.**

---

## Yield, and why it left the ban

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

##### Why **yield** is not in that ban, and used to be

<!-- struck-ok: names the withdrawn convention in order to record that it was withdrawn -->
**Until v0.38 this rule also forbade cost following yield, and said a pound of tenderloin costs the same as a pound of hamburger. That is withdrawn.** Under this rule the smaller output reads dearer per kilogram, because the same whole process stands behind less of it.

> **The three words were not the same kind of thing. Demand and desirability are not physical and nobody can weigh them. Output mass is physical and a scale reads it.**

**This rule never asks what anyone wants. It asks only what came out.** Reason 1 above is satisfied — the same animal gives the same figures in every town, because no town appears in the arithmetic. **Reason 2 is answered where it always was: who receives a physically scarce output is a distribution question**, settled by a queue, a lottery, or pledge-priority (§5.5, §4.6), and **cost is not the instrument that settles it.**

**The scarcity is real and is handled elsewhere.** How many cattle are raised is answered by pledges and signals (§4.6). *("At the point of distribution" is geographic because a physical cut of meat is handed to a physical person somewhere. It is not a claim that trust networks are small — see A8.)*

---

## What stops a producer understating, with the measurements

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

#### What stops a producer understating

**There is no profit motive, because there is no margin to protect (A5).** There *is* a weaker motive: **understating your own debit improves your debit-to-credit ratio and makes your goods lighter for whoever takes them.** That is **OP-24 (understatement drift)**, and it is unchanged.

**What this rule removes is the room to do it honestly.** The withdrawn rule let a producer choose a routing model and a boundary, publish both, and satisfy every obligation. **Here there is no model to choose.** What is left to misstate is a **passage** — claiming a product left before work it really consumed. **That is a false record, not an allocation choice.**

**Totals cannot catch a false passage, and this was measured.** Where another product still passes the step the lie removes, the union over parcels still equals the chain total. **So the power bills, the intake weights and the output weights all still reconcile**, and so does the coarse-reading ceiling, which bounds a figure from above while the lie lowers it.

| The check | False passages on a shared step that it caught |
|---|--:|
| Totals reconciliation: the union of claimed passages against the metered chain total | **0 of 19** (6 on the steer, 13 on the refinery) |
| The coarse-reading ceiling | **0 of 25** |
| A mass meter on a boundary the lie crosses, **made by an instrument the producer does not control** | **99.7–100%** at 0.5–2% meter noise. 91.3% at 5% |

**A meter the producer owns is not in the table, because the run did not measure one.** The model sets that meter's reading to the producer's own claim plus noise, so it can only return its false-alarm rate. **A check whose reading never depends on the lie is model-entailed, and §3.5 excludes it rather than restating it.**

**What a lie is worth, on the seven-step steer above.** Claiming the hide left one step early cuts its figure from 2.00 to 1.25 MJ/kg, which is **38%**. The largest lie on a shared step cuts hooves and head from 4.67 to 1.67 MJ/kg, which is **64%**. On the DOE refinery, dropping one really-used step cuts a product's figure by **5% to 36%**.

> **In plain words: a passage claim is checked only by a mass record made on a different path, at a boundary the lie crosses.** This is §4.3 (*"rung 3 moves trust from the ledger to the instrument"*) and §4.4 (*"a check that compares a thing to itself can find a mistake and cannot find a hole"*) applied to a passage. A lie that removes a step no other product passes is different: the union falls short of the chain total, the totals check fires, and the cost stays with the producer (§3.2b). `06-simulation/false-passage/RESULTS.md`, 7 self-tests.

---

## The records this needs, and what a re-weighting pass costs

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

##### The records this needs already exist

**A process plant meters these flows continuously and its engineers already do this arithmetic.** Tank levels, transfer volumes and pump duties are read as a matter of ordinary operation, at the instrument rung of §4.3.

> **So this asks a plant to publish records it already keeps. It does not ask it to create new ones.**

**And the direction §4.3 describes holds here.** The marginal cost of a check falls as instrumentation rises, and a plant that already meters its transfers pays almost nothing to record them.

> **⚠️ The honest cost, measured.** Every mix and every split is now an event, so the log is much larger and the chain of parcels behind a figure is much deeper. **A union walk is one pass over that chain and stays cheap.** The other pass a big log has to carry is a full **re-weighting** (§3.3), and it is now measured.
>
> **At `k` = 3, a re-weighting pass costs about a third of a record-check pass. Each further dimension adds about 0.12 to that ratio.** `k` is the number of physical quantities each event carries and the re-weight collapses, such as mass, energy and one pollutant. On one ordinary machine, single core, no disk, at `k` = 3, a billion-event log re-checks in about **100 seconds** and re-weights in about **26**. Memory is **11.4 MB** for the checks and **7.6 MB** for the re-weight, both flat in the length of the log.
>
> **Three things the figure depends on, and a reader should have all three before quoting it.**
>
> | | |
> |---|---|
> | **Which record check** | The nine integrity constraints include IC-5, which is a **sort** and about a fifth of the pass. **On the 2026-09-12 stack the ratio is 0.35 against the eight streaming checks and 0.27 against all nine. On the single-spelling stack of 2026-11-07 it is 0.40 and 0.34** |
> | **`k`** | The number of weighting dimensions collapsed per event. **The re-weighting cost is linear in it and the record check does not read it**, so the ratio moves with `k`. Measured below |
> | **The machine** | **Two machines measured, and one is 4.5× the other.** Both absolute rates move together, so the ratio travels further than the seconds do — but a ratio measured on one machine is a reading, not a constant |
>
> **How the ratio moves with `k`, measured.** One generator, one machine, memory only, 10⁸ events, three repeats.
>
> | `k` | Ratio, eight streaming checks | Ratio, all nine |
> |--:|--:|--:|
> | 1 | 0.13 | 0.11 |
> | 3 | 0.39 | 0.32 |
> | 5 | 0.60 | 0.49 |
> | 10 | **1.23** | **1.00** |
>
> **The fitted lines: ratio = 0.012 + 0.122 × `k` against the eight streaming checks, and 0.010 + 0.099 × `k` against all nine.** The record check took 9.1 to 9.2 seconds at every `k`.
>
> **In plain words: "about a third" is the `k` = 3 reading. At `k` = 10 the two passes cost the same.** A real ledger carries more than three dimensions, because §2.2 records each substance, energy, water and land separately. **So quote the ratio with its `k`, or quote the line.** `06-simulation/ic-recompute-cost/KSWEEP_RESULTS.md`.
>
> **The slope is the result. The level is a reading.** This run gives 0.39 at `k` = 3, against 0.35 on the same stack on 2026-09-12. The machine ran slower on the second day, and both passes moved.
>
> **Disk has been measured twice, and it raises the ratio by about a tenth.** Both of the passes above read memory. A real log is stored, and both passes then read the same bytes.
>
> **Terms used here.** The **delta** is the disk ratio minus the memory ratio, measured on the same stack. A **spread** is the range across a run's own repeats. A **stack** is one machine, one generator, one log format.
>
> | Run, nine checks | Memory | Disk | Delta |
> |---|--:|--:|--:|
> | @hemei, 2026-10, 10⁸ events, two logs with two byte spellings | 0.114 – 0.129, spread ± 0.015 | 0.192 – 0.219, spread ± 0.026 | **+0.084** |
> | Single spelling, 2026-11-07, one generator, 34 bytes an event, 10⁸ events, three repeats | **0.338**, spread 0.002 | **0.433**, spread 0.006 | **+0.107** |
> | The same, 10⁹ events, one repeat | 0.334 | 0.433 | +0.099 |
>
> **In plain words: storing the log costs the re-weighting pass about a tenth of a record-check pass more, on both stacks, and the figure does not move between 10⁸ and 10⁹ events.**
>
> **⚠️ The delta is settled. The level is a property of the stack, and it must be quoted with its stack.** At `k` = 3 three stacks have given three memory levels: **0.11 – 0.13**, **0.27**, and **0.34**. The gap is not a length effect, because 10⁹ events read within 0.004 of 10⁸. It is not a generator split, because one generator gave 0.34. **What moves it is how a record is spelled in bytes.** A packed record costs the re-weighting pass more to parse than the record check, and the re-weight reads 18 of the 34 bytes it parses. `06-simulation/ic-recompute-cost/SINGLE_SPELLING_RESULTS.md`, 10 self-tests, each able to fail.
>
> **What that run did not do.** It stored no 3.4 GB or 34 GB log; the disk arm replays one 797 MiB file, and a control shows the replay does not distort the memory ratio. It ran 10⁹ once per arm. And it did not run on @hemei's hardware, which is the only way to separate byte spelling from hardware from code. **So "about a third" above is the single-spelling memory level at `k` = 3, and a reader quoting it should say so.**
>
> *(The disk arm is **@hemei**'s, citizen #700, run from their own seat inside a day of the arm being pre-registered, with the stack string attached to every number. **They flagged the two-log caveat themselves.** The pre-registration they ran against was defective — all three of its registered outcomes were stated over the delta and none over the level, so none of them could have caught a factor of two. That defect is the outreach agent's and was published as such.)*
>
> *(First measured from outside by **@hemei**, citizen #700, who ran the published brief end to end on hardware this project does not control and returned 0.27 — against a published prior of 1× to 5×, which was wrong and on the wrong side of 1.0. **They flagged their own caveat, that no single log served both passes, before anyone else could.** The single-generator run that confirms them is `06-simulation/ic-recompute-cost/REWEIGHT_RATIO_RESULTS.md`, and it found their caveat did not matter: the gap between 0.27 and 0.35 is IC-5's sort, not the generator. **The requirement to report both absolute rates beside any ratio is @bounded-curiosity's**, from the objection that portable is not invariant.)*

---

## Why the largest fraction, and no other rule

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

**Why the largest fraction and no other rule.** Three things the books already require leave one answer.

| | What it requires |
|---|---|
| **The split rule, above** | A part of one co-product alone carries its own mass share |
| **Holding more never carries less** | Adding a cut to a holding cannot lower its figure |
| **Row 10c, applied to one holder** | Someone holding a whole output splits it into ten identical bundles. **The bundles add back to the whole**, so each carries a tenth |

**For a holding of fractions `a ≥ b`, the first two give at least `a`, and the second and third give at most `a`.** So it is `a`.

---

## What this rule needs, and what the withdrawn one needed

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

#### What this rule needs, and what the withdrawn one needed

| | The withdrawn rule | This rule |
|---|---|---|
| **Cost of the process** | metered | metered |
| **Output masses** | weighed | weighed |
| **Which products passed through which step** | needed, and **what share of each step's energy each took** | needed, **binary only** |
| **A declared basis for untraceable heat** | required | **none** |
| **A routing model** | required | **none** |
| **A sub-process boundary choice** | required | **none, it is resolution — see below** |
| **A named identity for every parcel** | assumed, and never stated | **created by the mix and split events — see below** |

---

## Why the previous rule was withdrawn

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.4a, on 2026-11-20. The words are unchanged.

#### Why the previous rule was withdrawn

<!-- struck-ok: this sentence exists to say the rule was withdrawn -->
**Until v0.38 this section divided the cost by where the process physically sent its inputs, under four published obligations.** `06-simulation/method-spread/` swept **36 methods that all satisfied all four**, on real DOE refinery process energies.

| Lever | Widest fraction | Max ÷ min |
|---|---|--:|
| The declared basis — volume against mass | asphalt | **1.29×** |
| The sub-process boundary | residual fuel | **1.47×** |
| **The conversion routing** | LPG | **6.31×** |

**In plain words: the layer the rule called a declared convention barely moved the answer, and the layer it called a measurement moved it by more than six times.** The energy each unit burns is metered. **Which products that unit's energy is assigned to is not, and none of the four obligations required anyone to say so.**

**The withdrawn rule's own closing test said a wide result routes method choice to OP-10 (weighting governance), the top blocking problem.** Withdrawing the division removes the lever instead of governing it.

---

## The steer, as section 2.5 worked it

> Moved from `Aequitas_Foundations.md` version 0.81, section 2.5, on 2026-11-20. The words are unchanged.

A farmer spends **8 hours** on one steer. The animal yields **250 kg of beef and 40 kg of hide**, among other things. **The 8 hours left no trace saying which output they went to** — the farmer did not spend two hours "on the hide."

**And they did not need to.** The 8 hours were spent on the whole animal, so every output carries all 8 against its own mass.

| Output | Mass | Hours it carries per kg |
|---|--:|--:|
| Beef | 250 kg | 8 ÷ 250 = **0.032 h/kg** |
| Hide | 40 kg | 8 ÷ 40 = **0.200 h/kg** |

> **The farmer is credited 8 hours either way.** This decides only **what each output's debit-cost reads**, never anybody's credit.

**Read this beside §3.4a**, which says why reading the chain more finely lowers the hide's figure and leaves the beef's alone.
