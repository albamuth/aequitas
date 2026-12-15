<!-- generated-from: Aequitas_Foundations.md -->
# Aequitas — Foundations, distilled

> ## ⚠️ THIS FILE IS GENERATED. DO NOT EDIT IT.
>
> **Every edit belongs in [`Aequitas_Foundations.md`](Aequitas_Foundations.md), which is the document this was made from.**
> An edit made here is lost the next time anyone runs the generator, and while it survives it is a
> second version of a rule — which is the failure this file exists to avoid.
>
> **Regenerate with:** `python bin/distill.py`

> **Source:** [`Aequitas_Foundations.md`](Aequitas_Foundations.md) · **version 1.4**
> **Size:** 131,999 bytes, from 271,356 — **49% of the source**

**What was kept:** section 1 (the axioms) word for word, every heading, every rule, every table, and
the stated result of every worked example. **What was dropped:** the explanation prose between them.

> **So this file is complete on rules and incomplete on reasoning.** If a rule here looks wrong or
> arbitrary, **the argument for it is in the source at the same section number.** Read that before
> concluding the rule is unsupported.

**Section numbers match the source exactly**, so a citation taken from here is valid there.

---

## Contents

- [0. What Aequitas is](#0-what-aequitas-is)
- [1. Axioms](#1-axioms)
  - [A1 (materialism of cost)](#a1-materialism-of-cost)
  - [A2 (time as measure)](#a2-time-as-measure)
  - [A3 (non-fungibility)](#a3-non-fungibility)
  - [A4 (no externalities)](#a4-no-externalities)
  - [A5 (cost, not price)](#a5-cost-not-price)
  - [A6 (derived, not stored)](#a6-derived-not-stored)
  - [A7 (universal accounting)](#a7-universal-accounting)
  - [A8 (no governing body)](#a8-no-governing-body)
- [2. Definitions](#2-definitions)
  - [2.1 The three criteria, and why they are the test](#21-the-three-criteria-and-why-they-are-the-test)
  - [2.2 Debit](#22-debit)
  - [2.3 Credit](#23-credit)
  - [2.4 Pledge](#24-pledge)
  - [2.5 The ledger, the consumption gate and the debit limit](#25-the-ledger-the-consumption-gate-and-the-debit-limit)
  - [2.6 Transactions and sales](#26-transactions-and-sales)
  - [2.7 Consent](#27-consent)
  - [2.8 Measurement and convention](#28-measurement-and-convention)
  - [2.9 What this document answers, and what it does not](#29-what-this-document-answers-and-what-it-does-not)
- [3. The ledger rules](#3-the-ledger-rules)
  - [3.1 Structure — an event log, not a balance](#31-structure--an-event-log-not-a-balance)
  - [3.2 The two kinds of debit — and the two components of property debit](#32-the-two-kinds-of-debit--and-the-two-components-of-property-debit)
  - [3.3 Debit is a vector, collapsed on demand](#33-debit-is-a-vector-collapsed-on-demand)
  - [3.4 Pollution from making stays with the maker; pollution from using belongs to the user](#34-pollution-from-making-stays-with-the-maker-pollution-from-using-belongs-to-the-user)
  - [3.5 An organisation's debit is its members' debit](#35-an-organisations-debit-is-its-members-debit)
  - [3.6 Retroactive re-weighting](#36-retroactive-re-weighting)
  - [3.7 Cost constants, and who checks them](#37-cost-constants-and-who-checks-them)
  - [3.8 Joint production](#38-joint-production)
  - [3.9 The books never balance — and must not](#39-the-books-never-balance--and-must-not)
  - [3.10 End-of-life, recycling, and product-as-pollution](#310-end-of-life-recycling-and-product-as-pollution)
  - [3.11 Land is not owned; a building has a remediation debt](#311-land-is-not-owned-a-building-has-a-remediation-debt)
- [4. What a trust network does](#4-what-a-trust-network-does)
  - [4.0 What a trust network is, and what this section covers](#40-what-a-trust-network-is-and-what-this-section-covers)
  - [4.1 It gives each person one account](#41-it-gives-each-person-one-account)
  - [4.2 It decides what counts as evidence, and publishes it](#42-it-decides-what-counts-as-evidence-and-publishes-it)
  - [4.3 It checks claims, and chooses how hard to check](#43-it-checks-claims-and-chooses-how-hard-to-check)
  - [4.4 It estimates what it cannot see, and says how much that is](#44-it-estimates-what-it-cannot-see-and-says-how-much-that-is)
  - [4.5 It credits work](#45-it-credits-work)
  - [4.6 It carries what people want made](#46-it-carries-what-people-want-made)
  - [4.7 It publishes its own workings, and settles disputes](#47-it-publishes-its-own-workings-and-settles-disputes)
  - [4.8 It takes people in, it merges with other networks, and it can end](#48-it-takes-people-in-it-merges-with-other-networks-and-it-can-end)
- [5. Settings: the baseline credit, the debit tolerance and the disparity ceiling](#5-settings-the-baseline-credit-the-debit-tolerance-and-the-disparity-ceiling)
  - [5.1 What the baseline credit is](#51-what-the-baseline-credit-is)
  - [5.2 The baseline credit follows from the axioms. It is not an allowance](#52-the-baseline-credit-follows-from-the-axioms-it-is-not-an-allowance)
  - [5.3 The value of the baseline credit is an economic setting, with a bound at each end](#53-the-value-of-the-baseline-credit-is-an-economic-setting-with-a-bound-at-each-end)
  - [5.4 Essentials are always affordable, by arithmetic first](#54-essentials-are-always-affordable-by-arithmetic-first)
  - [5.5 The disparity ceiling — what it bounds, and what it does not](#55-the-disparity-ceiling--what-it-bounds-and-what-it-does-not)
  - [5.6 Why hoarding does not beat the bound](#56-why-hoarding-does-not-beat-the-bound)
  - [5.7 What the simulations found](#57-what-the-simulations-found)
  - [5.8 The real-distribution comparison](#58-the-real-distribution-comparison)
- [6. Consequences](#6-consequences)
  - [6.1 Capitalism cannot function](#61-capitalism-cannot-function)
  - [6.2 Exploitation and pollution self-penalize](#62-exploitation-and-pollution-self-penalize)
  - [6.3 Regulators invert into services](#63-regulators-invert-into-services)
  - [6.4 Taxation is unnecessary](#64-taxation-is-unnecessary)
  - [6.5 Why the alternative-economy graveyard does not apply](#65-why-the-alternative-economy-graveyard-does-not-apply)
  - [6.6 There are no patents, and attribution is by recognition](#66-there-are-no-patents-and-attribution-is-by-recognition)
- [7. Where the rest of the project lives](#7-where-the-rest-of-the-project-lives)

---

<!-- tag: fnd-s0 -->
## 0. What Aequitas is
> **Aequitas is a universal accounting of material flows.** Every credit and every debit is a record of matter and energy moving through the world, attributable to the people who caused the movement. Cost is nothing other than this.
| Record | What it records | Where |
|---|---|---|
| **Credit** | Time that a person spent working | §2.3 |
| **Debit** | What a person took from the world, and from other people's work | §2.2 |
| **Pledge** | Hours of a person's own earned credit that they commit to something they want done. The hours that a person receives from pledges are that person's **backing** | §2.4 |
> **On the credit side, the substance is *time* — and time, not effort**. A credit records *time a human spent*, and the conceptual leap Aequitas asks of a reader is to see time itself as the finite thing being spent — like money is "spent" today, except that time is possessed by every person in exactly equal measure (24 hours a day) and can be neither hoarded, lent, nor transferred (A3 (non-fungibility)). Money accumulates without limit; time structurally cannot — you get 24 hours a day and no more, ever, and you cannot buy anyone else's. Effort, hazard, and skill are real differences between workers, but they resolve as *material* costs (A2 (time as measure)), never as a time-multiplier. So the spread of credit between two people is bounded by arithmetic, and what credit buys is the say over what gets made (§4.6, §5.5). *(That bound is conditional and is an absolute maximum rather than an expected spread; at `F` = 10 a very hard working life reaches about 1.6×, not 2.4×. See §5.5.)*
> **Credit is not wealth, and this document bounds no one's wealth.** Wealth is an accrual of material gains and property, and in these books property is debit (§3.2, §4.5). How much property a person can hold is set by the consumption gate `D ≤ ρ·(C + P)` (§2.5), and `P`, the backing other people have pledged to them, has no per-account limit (§5.5). So a person with many pledges behind them can hold more than a person with none, by any amount the pledgers' budgets allow. What makes that different from money is that backing is a one-time grant that cannot be lent, rented, charged for, or used to hire anybody (§5.5), and every hour of it was earned by a verified person who spent it once (§4.6).
## 1. Axioms

These are the immutable core. Nothing in Aequitas may contradict them, and nothing that varies below them may amend them (A8).

> **Each axiom below is a definition and nothing else.** What follows from it, why it holds, and what it rules out are in §2 onward, and each axiom says where to look. An axiom that argues for itself is doing another section's job.

**Two grounds stand behind the axioms. They are not axioms, and they are not numbered.**

> **Responsibility. A person answers for their own acts.**
> **Consent. A debit lands on a person by their own act, or by their acceptance. It never lands by another person's act alone.**

**They are stated here so that a reader can see where the rules come from.** Where a person has not consented, their autonomy comes first. *Where this is worked out: §2.2 for responsibility · §2.7 for consent.*

<!-- tag: fnd-a1 -->
### A1 (materialism of cost)

**Every debit is a record of a real material or energy flow. Every credit is a record of time a person spent working.**

**Work is something a human being does for a human being: for another person, for many people, or for themself. It makes a product to be consumed, it gives a service to be received, or it is enrichment.**

**Enrichment is knowledge, skill or culture that a person gains or passes on. It benefits society as a whole, also where it seems to benefit one person only.**

**What a person does only for their own rest or pleasure is not work.**

**No abstract, issued, or fiat quantity exists anywhere in the system.**

**A flow is attributed to whoever caused it. Only people act, so responsibility attaches to people, and never to a tool, a machine, or whoever owns one.**

*Where this is worked out: §2.2 for what a debit is and the grounding for attribution · §2.3 for what a credit is, and for the three kinds of work · §3.1 for why stocks, bonds and currencies never appear.*

<!-- tag: fnd-a2 -->
### A2 (time as measure)

**Time is a yardstick for summarising flows. It is not itself a substance with value.**

**Labour is never rate-scaled. One hour credits as one hour, whoever worked it.**

**Differences between workers — exertion, hazard, and skill — are recorded as material costs, never as a multiplier on time.**

*Where this is worked out: §2.3, with each of the three differences shown · §3.8 for why the unit of account never has to be chosen.*

<!-- tag: fnd-a3 -->
### A3 (non-fungibility)

**Every credit, every debit and every pledge is a unique record of one specific event.**

**A credit can never be transferred, traded, gambled, lent, or stolen.**

**A pledge is a grant of backing. It is drawn, one hour for one hour, from credit that the pledger earned. It names a person, or it names the conditions under which one person or more will be named.**

**A pledge is not a transaction. It is not a record of goods, of a service, or of enrichment, and it moves no debit.**

**Backing that is awarded to a person stays with that person permanently. It only rises. It cannot be taken back, reassigned, traded or lent, and it is not exchanged in a purchase.**

**Only debit moves, and it moves only by transferring the thing it is attached to.**

*Where this is worked out: §2.3 for why this follows from A1 rather than being a design choice · §2.4 for what a pledge is, what it is drawn from, and what backing cannot do · §3.8 for what a unique record means when a ledger is walked, and for where a parcel's identity comes from · §6.5 for the three separate jobs it does.*

<!-- tag: fnd-a4 -->
### A4 (no externalities)

**Every consequence of an activity remains inside the accounting. There is no "outside".**

**A consequence is assigned to whoever caused it and to nobody else, including a consequence discovered decades later.**

**Where causation is not yet resolved, the consequence is recorded and held explicitly unassigned, until an attribution witness exists.**

*Where this is worked out: §2.2 for the two things A4 asks and what it does not require · §3.6 for consequences found later · §4.4 for what a network cannot see, and for what an attribution witness is.*

<!-- tag: fnd-a5 -->
### A5 (cost, not price)

**Possession decides who has the debit that rides a thing. Taking a thing is taking on that debit; handing it on moves whatever moves with it.**

**A debit is taken on by a person's own act, or by their acceptance.**

**A thing's cost is the current best estimate of what was materially consumed to make it. Nothing is added to that figure, and nothing enters it that the thing did not consume.**

**There is no profit in exchange. There is only debit acquired and debit discharged.**

*Where this is worked out: §2.2 for how A5 and A1 divide the work · §2.6 for what a hand-off does · §2.7 for what acceptance is · §3.2 for which parts of a debit move and which stay · §4.5 for why a barn is not in the beef · §6.1 for what competition is left.*

<!-- tag: fnd-a6 -->
### A6 (derived, not stored)

**An account's standing is never stored. It is computed from the event log whenever anyone asks, by applying the current weighting model to the events.**

**The log is authoritative. A balance is not.**

*Where this is worked out: §2.5 for what a standing is · §3.1 for the log · §3.6 for what happens when the science improves.*

<!-- tag: fnd-a7 -->
### A7 (universal accounting)

**Every human is in the books, whether or not they take part. Credit and debit are estimated for everyone.**

**An estimated position becomes usable only when the person holds a verified account and observed records have replaced the estimates.**

*Where this is worked out: §4.1 for what an estimate is and is not · §4.4 for how a network estimates what it cannot see, and for a life rebuilt back to birth.*

<!-- tag: fnd-a8 -->
### A8 (no governing body)

**No organisation may acquire authority over the core rules. Governance is a property of the rules themselves, not of any institution.**

**The axioms above may not vary, and neither may the conformance requirements** — [`Aequitas_Conformance.md`](Aequitas_Conformance.md).

**Everything below them may differ from one trust network to the next. A network must publish what it runs, so that anybody else can re-compute its claims.**

*Where this is worked out: §2.9 for which settings vary · §2.3 for which activities a network may credit, and the boundary it may not cross · §4.0 for what a trust network is and how big one may be · §4.7 for what a network owes · [`Aequitas_Conformance.md`](Aequitas_Conformance.md) for the requirements this axiom makes invariant, every one of which is reachable from here and from nowhere else in §1.*

---

<!-- tag: fnd-s2 -->
## 2. Definitions
### 2.1 The three criteria, and why they are the test
### 2.2 Debit
> **A debit is a record that matter or energy was taken from the world, together with a statement of who holds the consequence.**
#### Whose debit it is
> **Only people act. A tool does not act, a machine does not, and neither does the owner of one.** So responsibility attaches to people, and never to machinery or to its owner.
#### What a debit is stored as
#### Every record is one link in a chain
##### An example, with the numbers
| Record | Amount for this loaf | Where the record came from |
|---|--:|---|
| Flour, water and salt | 0.8 kg | Sack F-1107. The mill handed it to the bakery at the bakery's door on Monday. The sack's record leads back to the mill, and from the mill to the farm |
| Gas | 0.15 m³ | Parcel G-2214. The gas company handed it to the bakery through the bakery's meter, on the day of baking. That is a hand-off, as the sack is. The parcel's record leads back to the people who extracted the gas and piped it |
| The baker's work | 0.2 h | The bakery's shift log for that day |
| Carbon dioxide from the oven | 0.3 kg | The gas that the oven burned: 0.15 m³ × 2.0 kg of CO₂ for each cubic metre |
#### Two kinds of debit
##### The loaf, after the sale
| Record | Kind | Whose it is after the sale |
|---|---|---|
| Flour, water and salt, 0.8 kg | Property | The buyer's. It went with the loaf |
| Gas, 0.15 m³, and the work behind it | Property | The buyer's. It is in the loaf's record, as part of what the loaf used up |
| The baker's work, 0.2 h | Property | Shared by holding time. The bakery held the loaf for some hours, and the buyer holds it from the sale |
| Carbon dioxide, 0.3 kg | Pollution | The bakery's people, permanently. The buyer did not light the oven |
#### A thing's cost is all the work it used up
> **All the work a thing used up on its way is tallied and counted as its cost.** The tally runs back through every step in the chain of records.
| Step in the chain | This loaf's share of the work |
|---|--:|
| The farm grew and harvested the wheat | 3 minutes |
| The mill ground the wheat and packed the flour | 1 minute |
| Drivers and a warehouse moved and stored the sack | 2 minutes |
| The gas company extracted and piped 0.15 m³ of gas | 0.6 minutes |
| **The material and the gas, counted in work** | **6.6 minutes** |
| The baker's work on the loaf | 12 minutes |
| **The loaf's cost, counted in work** | **18.6 minutes, which is 0.31 h** |
#### What a debit counts
> **A debit counts only what a person takes from the world or from other people.**
##### An example, with the numbers
| What the person did | Credit | Debit | Why |
|---|--:|--:|---|
| Ate food that has 0.4 h in its record | — | **0.4 h** | Taken from the world, and from the people who made it |
| Had a haircut that they asked for, 0.5 h | — | **0.5 h** | Another person's hours |
| Repaired their own roof, 2 h | 2 h | **2 h** | The hours are in the roof's record |
| Cooked their own dinner, 1 h | inside the 10 h | **0 h** | It is part of staying alive |
| Read a novel for pleasure, 2 h | 0 h | **0 h** | Rest and pleasure are not work |
| Stayed alive | 10 h | **0 h** | Their own time, in no thing |
#### A debit is a dated reading
#### What A4 requires
#### A pollutant is counted as the work of cleaning it up
> **The debit of a pollutant is counted as the work of putting the world back: the work of removing the substance, and the work of repairing what it damaged while it was there.**
##### An example, with the numbers
**The ledger stores 1 tonne, and not 50 hours.** The network calculates the hours when a person asks. When capture takes half the work, the same stored tonne comes to 25 hours, in every record that has one.
**What it does not do.** The figure is the work of a clean-up. It does not say how bad a harm was. The work of repair is harder to measure than the work of removal.
### 2.3 Credit
> **A credit is a record that a person spent an hour of their life on work. It is a true statement about the past, so it belongs to one person and never moves.**
#### Everyone earns at the same rate
| The difference | Where it lands |
|---|---|
| **Hard work** | The extra food a labourer eats is recorded as **real food-production cost** |
| **Dangerous work** | A harm discovered later is injected back as debit into the products and services made by the process that caused it (§3.6) |
| **Skilled work** | **Training is credited work in its own right, and its cost is settled at the time of training.** Nothing is charged to whoever uses the skill later (§4.5) |
#### What counts as work
> **A trust network may credit an activity only if that activity is at least one of these three things.**
| | What it means | An example |
|---|---|---|
| **Production** | Matter or energy is turned into something | Milling wheat into flour |
| **A service** | Something is done for a person, an organisation, or oneself, often with nothing to hand over | Setting a broken arm |
| **Enrichment** | A person gains knowledge, skill or culture, or passes it on | Teaching a child to read. Learning to read |
| It does not mean | Because |
|---|---|
| **A test of how much anybody valued the work** | Verification asks whether the work happened and whether a receiver accepted it. It never asks how much anyone valued it (§4.2). What people want is recorded by pledges and signals (§4.6) |
| **That the worker is left out** | A1 names the worker: *or for themself*. Whether a network counts the work of staying alive, and for how many hours, is still that network's choice (below) |
| **That rest and pleasure for oneself are work** | A1 says they are not. They are not needed to keep the person alive, and they benefit nobody else (below) |
| **That work can be for an animal or a thing** | Work on an animal or a thing is done for the person it belongs to. A pet groomer works for the dog's owner, and not for the dog |
> **The three categories decide whether an hour is creditable. They never decide how much it credits.** No rule in this system may credit production at one rate and enrichment at another, or divide a single hour between them (§4.5).
#### The three-category test is the boundary. What sits inside it is the network's choice
> **The three categories are the outer wall, and they do not vary. The list of always-credited activities sits inside that wall, and it does.**
#### Why enrichment is named separately
| The person | What the person gains | What society gains |
|---|---|---|
| An apprentice who trains as a plumber | A trade | A plumber who gives services that people need |
| A student of English literature | Knowledge of a subject | A scholar who contributes to society |
| A child in the fifth year of school | Reading, writing and arithmetic | A person who is becoming able to contribute to society |
##### An example, with the numbers
**A network with `F` = 10 h/day credits a school day as 5 hours.** *(Illustrative digits.)* A child in the fifth year of school is credited 10 + 5 = 15 hours for that day. The 5 hours are the child's own time, and they are in no thing, so they add 0 hours of debit (§2.2).
**Rest and pleasure are different.** What a person does only for their own rest or pleasure benefits nobody else, and A1 says it is not work (below).
##### A network ratifies the kinds of enrichment that it credits
> **So a network ratifies the kinds of enrichment that it credits, with one published evidence rule for each kind. Aequitas does not say which kinds a network ratifies, and it does not say how a network decides.**
| What a network could decide | What follows |
|---|---|
| **Study, under a rule that rests on accreditation** | A student's hours are credited when an accreditor on the network's published list recognises the school. 1,000 hours at a recognised school are 1,000 h of credit. 1,000 hours at a school that no accreditor recognises are 0 h |
| **Schooling on the essential list** (§4.2) | The child is credited for the hours of study and the teacher for the hours of teaching, and those hours add no debit to anybody. A class of 25 children and a school day of 5 hours add 25 × 5 + 5 = 130 h of credit and 0 h of debit |
| **Research** | A research fund works by pledges (§4.6). The network holds the pledged hours and releases them under criteria that it published. The researchers receive backing and no credit. A network can instead put a kind of research on its essential list, and then it credits the work |
#### Keeping yourself alive is work a network may recognise
> **A network publishes what it recognises as work. Time spent on recognised work is credited, at one hour for one hour** (§4.2).
##### Why it is work: six steps from the axioms
| # | The step | From |
|--:|---|---|
| 1 | A credit records time that a person spent working. The measure is time. It is not effort, and it is not output | A1, A2 |
| 2 | Work is something a human being does for a human being. The test does not ask who pays, or whether anybody does | A1 |
| 3 | To keep a human being alive is work. A person has to be fed, washed and rested, every day. When a nurse or a parent does it, a network credits the hours | A1, §4.5 |
| 4 | The human being a person works for can be themself | A1: *or for themself* |
| 5 | So the hours a person spends keeping themself alive are hours of work. Every living person works them, on every day | Steps 1 to 4 |
| 6 | A network that counts this work credits those hours, at a published number for each activity | A7, §5.1 |
###### An example
**What is credited is the time, and never the act.** A credit does not measure value, so it cannot be based on effort. Effort differs from one person to the next, and no instrument reads it. Time is the one measure that every person lives through in the same way. So a network does not reward sleep. It credits the time that staying alive takes.
**These hours add no debit.** A debit counts only what a person takes from the world or from other people (§2.2). The food a person eats is debit. The hour they spend eating it is their own time.
**The number of hours is an estimate that the network publishes.** A network does not check how long anybody slept. It decides how many hours a day self-care takes, publishes that number, and credits it to every living member (§2.8, §5.1). A7 already has a network estimate what it cannot measure, by a published method. One purpose of the number is to keep the spread between people small (§5.5).
**The evidence is proof of life.** A verified living human has demonstrably maintained itself. It is the strongest evidence in this system and costs almost nothing to check (§4.2). Any contact with the network is proof: a shift log, a purchase, a pledge. So the baseline credit is given at a contact, for every day since the last one, and never at a set time of day.
###### An example, with the numbers
**A network with `F` = 10 h/day.** A member makes no contact with it for 7 days. At the next contact the network credits 7 × 10 = 70 hours.
##### The baseline credit is one figure for all of self-care
> **The baseline credit is one figure for everything a person does to keep themself alive. A network does not record how a person spent those hours.**
###### An example, with the numbers
**A network with `F` = 10 h/day, of which 1 hour is for eating and preparing food** (§5.1). On one day a person spends 1.5 hours on cooking and eating. On the next day they spend 0.5 hours.
| | Credit for self-care |
|---|--:|
| The day with 1.5 hours of cooking and eating | **10 h** |
| The day with 0.5 hours | **10 h** |
| A claim of 1.5 hours of cooking for oneself as separate work | **0 h** more |
##### Rest and pleasure for oneself are not work
> **What a person does only for their own rest or pleasure is not work (A1). A network credits none of those hours.**
| The hours | Credit | Debit for those hours |
|---|---|---|
| **Needed to stay alive:** sleep, eating, washing, cooking for oneself | The baseline credit, as one figure | None (§2.2) |
| **Work on a thing that the person holds:** a repair of their own roof | The hours worked | The same hours, in the thing's record (§3.2) |
| **Rest and pleasure:** a novel, a game | None | None |
##### What the three-category test does not license
### 2.4 Pledge
> **A pledge is a grant of backing. A person commits hours of their own earned credit to something they want done. The person or people that the pledge names receive those hours as backing.**
#### What a pledge is drawn from
| | What happens on the day of the pledge |
|---|---|
| The pledger's credit | It does not move, and it does not fall (A3) |
| The pledger's pledge budget | It falls by the hours pledged. No path returns them |
| The pledger's debit | It rises by 0 h |
#### What a pledge names
#### A pledge is not a transaction
> **A pledge is not a record of goods, of a service, or of enrichment, and it moves no debit** (A3).
##### An example, with the numbers
| | What the records show |
|---|---|
| The pledger's debit | +0 h. They accepted nothing on the record |
| The pledger's pledge budget | −20 h, permanently |
| The maker's debit for the chair | **All 20 h stay with the maker** |
| The maker's credit for the hours that made the chair | Not counted. Credit for goods counts when a receiver accepts a hand-off (§4.6), and there was none |
| The maker's backing | +20 h |
**In plain words: the maker keeps the whole cost of the chair, so the maker gains no material thing from the reward.**
**Aequitas does not restrict such agreements.** Its rules remove profit, rent and interest, which are the means by which a few sellers dominate a market (§6.1). They leave people free to decide what to pledge for, and what to give for a pledge.
#### What backing is, and what it cannot do
> **Backing that is awarded to a person stays with that person permanently. It only rises** (A3).
| Backing cannot be | Because |
|---|---|
| **Taken back** by the pledger | The pledger's budget was spent on the day of the pledge |
| **Reassigned** to another person, in life or at death | It is a record of one grant to one person |
| **Traded or lent** | It never moves, as a credit never moves |
| **Exchanged in a purchase** | A purchase adds to the buyer's debit. It takes nothing from their backing, and the seller receives none of it (§2.6) |
| **Pledged onward** | A pledge budget is credit that the person earned, and nothing else |
##### An example, with the numbers
| What happens | The result |
|---|---|
| She takes a thing that reads 500 h | Her debit rises by 500 h. Her backing stays 30,000 h. The seller's backing rises by 0 h |
| She tries to pass 10,000 h of her backing to her daughter | Not available. Her backing stays 30,000 h. Her daughter's rises by 0 h |
| She pledges to other people | Her pledge budget is 146,000 h, the credit she earned, less what she has pledged already. Her backing adds 0 h to it |
| One of the 300 pledgers wants 100 h back | Not available. The pledger's budget stays spent |
| She pledges 50 h to a fund for a clean river | Her pledge budget falls by 50 h on that day. Nobody's backing rises yet. When the fund's conditions name two workers, their backing rises by 50 h between them |
### 2.5 The ledger, the consumption gate and the debit limit
> **A person's ledger is three numbers, side by side.**
> **`C`, their credit — every hour of their life the books have recorded as work.**
> **`D`, their debit — every hour their consumption is currently reckoned to cost, once the bundle of physical quantities is converted at today's weightings.**
> **`P`, their backing — every hour that pledges have awarded to them (§2.4).**
> **`D ≤ ρ·(C + P)`**
##### An example, with the numbers
| | Credit `C` | Backing `P` | Debit `D` | May still take on, `ρ·(C + P) − D` |
|---|---|---|---|---|
| **A — stays alive, and works 1,000 h a year** | 40 × (3,650 + 1,000) = **186,000 h** | 0 | 40 × 1,380 = **55,200 h** | **168,000 h** |
| **B — stays alive, works nothing, consumes the same** | 40 × 3,650 = **146,000 h** | 0 | **55,200 h** | **120,000 h** |
| **C — like B, and 300 people have pledged 100 h each to them** | **146,000 h** | **30,000 h** | **55,200 h** | **156,000 h** |
**Nobody's numbers ever went down.** A's extra work did not cancel A's consumption. It widened the gap between figures that only grow. C's credit did not move either — three hundred people spent their own lifetime pledge budgets, permanently, and got nothing back (§4.6).
### 2.6 Transactions and sales
> **A transaction is a hand-off. One person gives another a physical thing, and the debit riding with that thing goes too. That is a sale, and there is no other kind.**
##### An example, with the numbers
| | The shop, before | The buyer, after |
|---|---|---|
| The metal | 18 kg | **18 kg.** It moved with the bicycle |
| The making-hours | 40 h, the shop's holding-time share so far | starts at **0 h**, and grows the longer they keep it |
| The shop's collection fuel | 3 h | **0 h.** The shop burned it, so the shop keeps it |
**So a second-hand bicycle starts cheap for a new owner and grows heavier the longer they hold it.** No margin was taken, no money is visible to the books at all (§4.8), and the only thing that moved was an object and its debit.
### 2.7 Consent
> **A debit lands on a person by their own act, or by their acceptance. It never lands by another person's act alone.**
#### The rules this is the reason for
| The rule | Where | What consent says about it |
|---|---|---|
| Pollution from what a person used up stays with that person | A4, §3.4 line 1 | The people it affects accepted nothing |
| Pollution that belongs to a thing goes with the thing | §3.4 lines 3 and 4 | The new holder accepted the thing, and what it holds with it |
| Nobody can be made to receive anything | §2.6 rule 2 | Acceptance is required |
| A gift that is not recorded leaves the debit with the giver | §2.6 rule 3 | No acceptance is on record |
| Work adds to a holder's debit only if the holder accepted it | §3.2 | Acceptance is required |
| A member takes on a share of what an organisation takes on | §3.5 | The member authorised it by joining |
| A non-participant is never charged for an estimate | §4.1 | They accepted nothing |
##### Four cases, with the numbers
| The case | What is recorded | Whose debit |
|---|---|---|
| **A pollutant.** A kiln's fuel releases 30 kg of CO₂ | 30 kg | **The kiln's people.** Nobody who breathes it agreed to it |
| **A gift.** A carer buys 2 kg of food and gives it to a child, with no hand-off recorded | 2 kg | **The carer.** The books still show the carer holding it |
| **Care without consent.** A surgeon works 3 h on an accident victim who is unconscious | 3 h of credit for the surgeon | **0 h on the patient.** They agreed to nothing |
| **A proxy.** One member buys for a co-operative of ten, and takes on 24,000 h | 24,000 h | **2,400 h on each member**, at equal hours worked. A person who never authorised the purchase takes on 0 h |
#### The limits of consent
| It does not mean | Because |
|---|---|
| **Consent to the figure** | A person consents to an act: a purchase, a service. The weight of that debit is a dated reading, and §3.6 re-weighs it when the science improves. Nobody is asked again |
| **A right to stay unrecorded** | Consent governs debit. It does not govern recording. A7 puts every human in the books whether they take part or not (§4.1) |
| **A measure of harm** | Autonomy is the reason a pollutant stays with whoever released it. It does not set the size. The size is the work of cleaning it up (§2.2) |
#### What Aequitas leaves to each network
### 2.8 Measurement and convention
> **Did the thing being divided leave a physical trace?**
>
> **Where it did — measure it.** Feed energy, the heat needed to crack crude oil, and a turbine's trade-off between heat and power are facts about a process.
>
> **Where it did not — declare a convention and say so.** A convention is a choice the system makes and names. Holding time, hours worked and the baseline credit's published durations are used this way.
>
> **Or refuse to divide.** Where nothing was divided in the world, the system need not divide it in the books either. Nothing is chosen, so this is not a convention.
> **A figure computed at a network setting is printed beside that setting.** The settings are the ones §2.9 lists, such as the baseline credit `F` and the debit tolerance ρ. At `F` = 10 and ρ = 1.2 the baseline credit alone balances 4,380 h of debit a year, against a median lifestyle of 1,380 h. At `F` = 2 it balances 876 h. So "the consumption gate never binds" is true at the first setting and false at the second, and a sentence that drops the setting reads as a fact about every network.
#### What this system divides, and how
| The quantity | What it is | The rule |
|---|---|---|
| **A team's credit, split across its members** | **Not a convention at all.** It dissolves | Credit is time worked (§2.3), so **each member is credited their own hours.** Nobody ever needs a figure saying the welder caused 40% of the bridge, because credit was never a share of the output |
| **One process's cost, split across its several outputs** | **Not a convention either. It is refused** | **Nothing is split.** Every co-product has the whole process cost against its own output mass (§3.8). The energy was not spent partly on one output — it was spent entirely on both |
| **An organisation's debit, across its members** | **A convention, on a measurable basis** | **Hours worked**, which are already recorded for credit and already capped at 24 a day by IC-7, so the basis adds no new lever (§3.5) |
| **The hours a baseline credit activity counts for** | **A convention, on a measurable basis** | **Proof of life is the physical trace: it shows the person lived the day.** How long each recognised activity took is not read off the person. The network publishes one duration per activity, and every living subscriber is credited that duration (§2.3, §5.1). **At `F` = 10, a person who sleeps 6 hours is credited 10 h that day, not 8 h** |
| **A durable asset's creation-cost, split across its holders** | **A convention, on a measurable basis** | **Holding time is a physical trace, so the split is measured rather than invented:** your share is your holding time divided by the total holding time over the asset's whole life (§4.5) |
| **A pledge, across the credit records it is drawn from** | **A convention, on a measurable basis** | **In proportion to the hours of each record that the pledger has not yet pledged.** Those hours are recorded. Which of them a pledge used left no trace (§2.4) |
#### Shared overhead is not divided
> **The project's hard problem is division, and specifically division of what left no trace.** See the objections register, §0.
### 2.9 What this document answers, and what it does not
> **Cost accounting is the principle. Records and data collection are praxis, carried out by implementers.**
#### The test for what belongs here
> **If a principle survives at both ends of a dial, the dial is not part of the principle.**
#### Which settings vary from one network to the next
| The setting | Where it is described |
|---|---|
| **The weighting model** — what a kilogram, a joule or a tonne of CO₂ costs in hours | §3.6, §3.7 |
| **The baseline credit, `F`** — how many hours a day count as the work of staying alive | §5.1 |
| **The debit tolerance, ρ** — the multiplier in the consumption gate | §2.5, §5.3 |
| **The privacy practice** — how much anyone can see | §4.7 |
| **The verification rung** — how hard the network checks a claim | §4.3 |
| **The list of always-creditable activities** — inside the boundary §2.3 fixes | §2.3 |
| **The size of the network** | §4.0 |
| **What counts as consent, and who may give it** — to a hand-off, to a service, or to a purchase made for other people | §2.7, §4.6 |
| **What counts as essential care** — the published list of work that continues a person's life, and the evidence each entry needs | §4.2, §4.5 |
#### What is out of scope, explicitly
| Out of scope | Whose question it is |
|---|---|
| Data-protection and erasure law | The implementer, under its own jurisdiction. Research: [`Law_gdpr-right-to-erasure.md`](../02-research/Law_gdpr-right-to-erasure.md) |
| Data security, backups, key management | A technology problem (§4.8) |
| The corporate or legal form of a trust network | The implementer |
| Which cryptography, which database, which protocol | The implementer |
| Whether the ecosystem converges to one network | A prediction, not a design input (§4.8) |
| **How a cost constant gets audited** — who replicates, what triggers a review, how a contested constant is handled while it is contested | The implementer (§3.7). **That it must be answered is not out of scope**; the five properties in §3.7 are conformance items 16a–16c |
| **How finely a process chain is resolved** — which steps a facility reads separately | The industry (§3.8). **The rule is fixed here and needs no method**; resolution only ever moves a figure downward, so nothing has to be policed |
> **The dial test is the standing screening question for anything proposed for these documents. What it leaves behind is a set of conformance requirements, never an architecture** — [`Aequitas_Conformance.md`](Aequitas_Conformance.md). What must be true, never how to build it.
## 3. The ledger rules
### 3.1 Structure — an event log, not a balance
#### What never goes in the log: financial instruments
> **Stocks, bonds, currencies, crypto-tokens, options and other financial claims never appear on any ledger.** They are exactly the abstract, issued quantity A1 excludes, because they are not matter and not energy.
##### An example, with the numbers
**The effect was measured.** Entering the previously wealthy into the books material-only collapses the observed inequality tail by about three orders of magnitude against their paper net worth — money wealth reaches roughly 10⁶ × the median, while material consumption reaches roughly 670 × (§5, `06-simulation/scenario-suite/q4_locked_ledgers.py`).
**The reason is not a rule. It is that consuming physically takes time, and nobody has more than 24 hours in a day.**
### 3.2 The two kinds of debit — and the two components of property debit
### 3.3 Debit is a vector, collapsed on demand
> **One rule follows immediately: any division of a debit — across co-products, across a team, across anything — is computed on the vector, per dimension, *before* collapsing.**
>
> Divide the collapsed number instead, and whoever maintains the weighting model controls every allocation in history without anyone seeing it happen. Divide per dimension, and the split does not depend on the weighting at all: two communities running different weighting models compute the same split, and disagree only about what it weighs. This closes one route into OP-10 (weighting governance).
### 3.4 Pollution from making stays with the maker; pollution from using belongs to the user
> **1. Pollution from what a maker uses up to make a thing stays with the maker, permanently.** The maker is the last user of its fuel, its power and its chemicals, so this is line 2 applied to a maker. That pollution never attaches to the thing the maker sells, and it never reaches a buyer.
> **2. Pollution caused by *using* a thing belongs to whoever uses it.**
> **3. A thing that will pollute when it is used has that future pollution as part of its debit, in physical units, and it moves with the thing.**
> **4. Pollution that a thing's own material gives off in becoming that thing is part of the thing's debit, and it moves with the thing.**
##### The test for line 4
> **A release is the thing's own when it is made of the thing's own material, and the make-up of that material fixes the amount.** What a maker uses up to run the process is the maker's (line 1).
| | The rule | Why |
|---|---|---|
| **The ceiling** | The amount is at most what the material's make-up fixes: 44 kg of CO₂ for every 100 kg of limestone. **A release above that came from something the maker used up, and it falls under line 1** | Without a ceiling, a maker could report its fuel's pollution as the product's, and the debit would leave with the goods |
| **The record** | What rides the thing is what was measured as released. **A release that a maker captures is not recorded** | A record of CO₂ must come from a measurement of CO₂ (below) |
| **Counted once** | The part that rides the thing is not also on the maker | A ledger walk counts a parcel once (§3.8) |
| **Where the make-up fixes no amount** | The amount is a number the network publishes, with its method and its uncertainty | It is a cost constant, and §3.7 governs it |
| The release | Made of the thing's own material? | Does the make-up fix the amount? | Whose |
|---|---|---|---|
| CO₂ from limestone as it becomes cement | Yes | Yes: 44 kg for every 100 kg | **The cement's** |
| CO₂ from coke in a blast furnace | **No.** The carbon is the coke's, and the coke is used up. A furnace that uses hydrogen gives off water | — | **The steel maker's** (line 1) |
| Waste rock from gold ore | Yes | Yes: the weight of the ore, less the weight of the gold | **The gold's** |
| Methane from cattle | Yes: its carbon is the feed's, and the feed becomes the animal | **No.** It changes with feed and breed | **The beef's, at a number the network publishes** |
> **Where the make-up fixes no amount, the published number is a lever.** A network that sets cattle methane low moves debit off every buyer of beef at once. That is the understatement drift of §3.7 (OP-24), in one more place.
> **The debit rides the parcel, and handing on the unburned parcel is the only thing that sheds it.** Once the fuel is burned the debit is consumption debit on whoever burned it, and §3.2 already makes that permanent.
##### An example, with the numbers
| | What the log stores | What the ledger reads |
|---|---|---|
| At the hand-off | **40 litres** | 40 × 2.31 = 92.4 kg, at 0.05 h per kg → **4.62 hours** |
| The refinery's own process emissions | on the refinery's own log | **0 hours on the buyer.** They never transfer |
| **After a better capture method halves what remediation costs** | **still 40 litres** | **2.31 hours** |
| **If the buyer sells the 40 litres on** | the litres move to the new holder | **0 hours on the seller** |
**The stored quantity never changed. Only the weighting did.** This is §3.3 working: a debit is a bundle of physical quantities, converted into a single figure only when somebody asks. A system that stored 4.62 hours instead of 40 litres could not re-read itself when the science improved.
> **How line 3 stands beside A5, and beside the end-of-life debit.**
>
> **It is not part of the thing's cost, so A5 (cost, not price) is unaffected.** A5 governs what a thing cost to make. Line 3 governs what a holder has on their debit while they hold the thing. A litre of petrol's creation cost and the CO₂ its burning will release are two separate lines on the debit vector (§3.3), and neither is inside the other. Nothing was added to the petrol's cost figure.
>
> **It is not a second charge on top of §3.10.** For an object whose pollution *is* its disposal — a plastic bottle rather than a litre of fuel — line 3 and §3.10 describe one quantity, recorded once. Line 3 says where the quantity is while the object is held. §3.10 is the terminus rule, saying where it lands when nobody will take the object on. An implementation that charges both has counted one physical fact twice.
**Why the four lines agree with the axioms.** Only the miner acted to pollute, so A1 puts the pollution of what the mine used up on the mine's people. The 44 kg of CO₂ are part of the material that the cement consumed, so A5 puts them in the cement's cost, and a buyer takes them on by accepting the thing (§2.7). Cost never passes to a person who did not cause it, in either direction: not to a buyer, and not back to the first human activity (§4.5).
**Electricity follows the same four lines.** A generating company buys fuel, holds it, and burns it. Line 1 puts the emission on the company, and §3.5 makes that its members' debit. The consumer never held the fuel. The record of a kilowatt-hour holds the labour and materials that the process used up, read against its own output (§3.8). A physical emission is never attributed by a supply agreement: a record of CO₂ must come from a measurement of CO₂ (A1).
| A generating company for one year. *(Illustrative digits.)* | | Who holds it |
|---|--:|---|
| 200 staff at 2,000 hours each | 400,000 h | |
| What the record of a kilowatt-hour holds, with 4 TWh delivered | 400,000 ÷ 4×10⁹ = **0.0001 h** | The consumer, with the kilowatt-hour |
| A household that draws 300 kWh a month | **0.03 h** | The household |
| The year's combustion: 1,000,000 tonnes of CO₂ at 0.05 h/kg | **50,000,000 h** | The company, permanently |
| Each member's share, 1 ÷ 200 | **250,000 h** | Each of the 200 (§3.5) |
**What it does not do.** A consumer's own ledger does not move when they shift a load from peak to overnight.
**The consumer signal is not lost.** §4.4 requires goods to have records of their origin, so a non-transferable provenance/footprint record travels with the product. Buyers and pledgers can still see and prefer low-pollution goods; only the *debit* is pinned to the causer. See §6.2 for why this makes the anti-pollution incentive *stronger*, not weaker.
### 3.5 An organisation's debit is its members' debit
> **An organisation's account is a view of its members' positions, not an owner of them. Every debit an organisation's members caused while acting for it is, at the same time, their own debit, divided among them in proportion to the hours each worked for it.**
#### An example, with the numbers
| | |
|---|---|
| Total member hours | 10 × 2,000 = **20,000 h** |
| Each member's share of the hours | 2,000 ÷ 20,000 = **10%** |
| Each member's share of the debit | 10% × 24,000 = **2,400 h** |
**Now close the co-operative and open a new one with the same ten people.** Each member still has 2,400 h of debit. Repeat the year, and each has 4,800 h. After ten rounds each has 24,000 h. The count never resets, so closing the co-operative escapes nothing.
#### What this rule does not divide
> **This is a declared convention, and not a measurement** (§2.8). Hours worked leave no trace pointing at any particular debit the organisation took on. Hours are chosen because they add no new lever — they are already recorded for credit, already capped at 24 a day by IC-7, and already the basis §6.1 and §4.6 use. A different basis, such as an equal split or a seniority weighting, would be a new thing to game.
### 3.6 Retroactive re-weighting
> **A flow is a *pollutant* only above the rate at which the natural world remediates it unaided.**
> **The transaction-time rule.** Because figures move, the consumption gate must not. `D ≤ ρ·(C + P)` is evaluated at the moment of the transaction. A later re-weight, re-split, or coverage revision changes what a person may take on in future; it never retroactively invalidates a completed act.
>
> Without this, a dynamic ledger implies retroactive liability — a revision could make a past purchase an offence — and no one should adopt a system that does that. Re-weighting corrects *the record of what things cost*; it does not reopen *what people were permitted to do* under the record as it then stood.
### 3.7 Cost constants, and who checks them
> **How a cost constant gets audited is a trust-network design problem, not a foundational one.** This section states the problem and the properties any answer must have. It does not supply the answer.
#### The problem
#### Whose problem it is
> **Auditing cost constants is one of the problems a trust network exists to solve.** How it does so — who replicates, how replication is commissioned, what triggers a review, how a contested constant is handled while it is contested — is the network's design, published and checkable like everything else it does.
| # | What must hold | Why |
|---|---|---|
| **1** | **Two unaffiliated replications before a constant may re-weight history.** | Retroactivity is too powerful to trigger from a single source. |
| **2** | **Every constant is published with its method, its version, and its uncertainty interval.** | A constant nobody can re-derive is an authority assertion. Without an interval, "how well is this known" has no answer. |
| **3** | **Review is triaged by magnitude × concentration of beneficiary**, never by magnitude alone. | A materiality threshold alone helps an attacker, whose job then becomes making a falsification look immaterial. |
| **4** | **A network's membership composition is public.** | **A network concentrated in the sector it audits is captured by construction.** This makes capture a *detectable screening property* rather than a rule anyone enforces. General-membership networks are structurally sounder than sector-specific ones. *(The co-op form does not fix this: the conflict is directional, not monetary — Arthur Andersen was paid by Enron, and a client-owned Andersen would have been worse.)* |
| **5** | **The network states which constants it has not reviewed, and how old each reading is.** | The floor rule (§4.4) applied to weights: an unreviewed constant is a floor on confidence, never a value. |
> **Coverage has something weights do not: two parties with a private interest in getting it right.** The instrumented producer, materially harmed when undocumented produce prices too cheaply, and the dark producer, who cannot transact inside the system until they onboard (§4.4). Neither requires the residual to be allocated to anybody, which matters, because it is not.
>
> **This is why OP-24 is narrower than it looks: the audit of *extent* has interested parties; the audit of *weight* does not.** That asymmetry is the useful thing this section knows.
#### What is not scoped out
> **So a network that cannot show how it audits its constants is not conforming. It is not free to have no answer.**
### 3.8 Joint production
#### Resolution is opportunistic
> **The distinguishing test is whether the divided thing left a physical trace.** Where it did, measure. Where it did not, first ask whether it has to be divided at all — and if it does, declare a convention (§2.8) and say so.
#### What the problem is
#### The rule
> **A joint process's cost is not divided. Every co-product has the whole cost of the process it came through, read against its own output mass.**
##### An example, with the numbers
| | Energy | Labour |
|---|--:|--:|
| **Co-product A**, 100 kg | 100 ÷ 100 = **1.000 MJ/kg** | 10 ÷ 100 = **0.100 h/kg** |
| **Co-product B**, 300 kg | 100 ÷ 300 = **0.333 MJ/kg** | 10 ÷ 300 = **0.033 h/kg** |
| **Pollutants**, 50 kg | see below | — |
**The 50 kg of pollutants came out of the 500 kg of materials, so they are the products' own** (§3.4, line 4, where the materials' make-up fixes them). They are recorded the way the energy is: whole against each co-product's own mass, 0.500 kg for each kg of A and 0.167 kg for each kg of B, and a ledger walk counts the 50 kg once. The pollution from the fuel behind the 100 MJ is a different record. The producer used that fuel up, so it stays with the producer, permanently (§3.4, line 1).
**The producer ends level.** They hold the process's whole cost and discharge it to each buyer as each co-product is handed on. The pollution from what the producer used up does not move.
> **A2 is why this problem has an answer at all.** Every other attempt had to pick one unit of account and defend it: split by mass and energy-heavy outputs read as free; split by energy and heavy outputs read as free. A2 removes the choice, because every physical quantity in the ledger is a stand-in for the hours it takes to produce or clean up. The universal is the denominator, not the carrier. Here it goes further: with no split to compute, no basis has to be named at all.
#### Reading a chain more finely changes the figures one way only
> **A coarse reading is a ceiling on a fine reading of the same chain.** A product has the cost of the steps it passed through, divided by its own mass. Those steps are a subset of all the steps, and the mass is the same either way, so the coarse figure can never be lower. Equality holds only for a product that passes through the whole chain.
##### An example, with the numbers
**One 600 kg steer. 20 hours of labour and 500 MJ across seven steps** — kill, hide removal, blood and organs, hooves and head, dry-aging, butchering, packaging. *(Illustrative digits.)*
| Co-product | read as one block, MJ/kg | read as seven steps, MJ/kg |
|---|--:|--:|
| hide, 40 kg — leaves at step 2 | 12.50 | **2.00** |
| organs, 60 kg — step 3 | 8.33 | **2.00** |
| hooves and head, 30 kg — step 4 | 16.67 | **4.67** |
| **packaged beef, 250 kg — step 7** | **2.00** | **2.00** |
**In plain words: reading the chain finely lowers the figure for anything that leaves early, and leaves the figure for the thing that goes all the way through unchanged.** The hide never entered the dry-aging room, and dry-aging is 300 of the 500 MJ.
**Three things follow.** A coarse reading errs against the producer, never for them, which is the direction §4.4's label rule asks for. A producer wanting a lower figure has to buy more measurement, so the incentive points at better instruments. And resolution is not a lever to police, because a finer reading is simply a truer description of what the product consumed.
#### The arithmetic only works because a debit is a record, not an amount
> **A debit is a pointer at an identified parcel, not a quantity.** Co-product A's 100 MJ and co-product B's 100 MJ point at the same 100 MJ — one supplier, one delivery window, one record.
> **So a ledger walk is a union over identified parcels, never a sum. A parcel reached by two paths is counted once.**
##### An example, with the numbers
**One buyer takes both co-products from the worked example above.** A's record says 100 MJ, parcel `E-8841`. B's record says 100 MJ, parcel `E-8841`. The buyer's `D` gains 100 MJ. One parcel, named twice.
**Two different buyers who take one each take on 100 MJ each, and neither ledger is wrong.** §3.9 already rules out adding them: *sums are not meaningful; two separate numbers are.*
**A sum in place of the union overstates.** Across 128 readings of one refinery, the union returns the chain total every time. A sum returns 111 different answers, and the highest is 7.00 times too high (conformance requirement 10b).[^chain-resolution]
#### Where a parcel's identity comes from
> **A parcel's identity is created by an event and is never assumed.**
>
> **A mix is an event. It creates a new parcel, and the new parcel points back at every parcel that went into it.**
> **A split is an event. It creates a child parcel for each part, and every child points back at its parent.**
##### An example, with the numbers
**Two deliveries of the same gas arrive on the same day from the same supplier, 100 MJ each.** Without the mix event, a reader cannot tell one delivery read twice from two deliveries — and the difference between those two answers is a factor of two.
| | |
|---|--:|
| Parcel `E-8841` | 100 MJ |
| Parcel `E-8842` | 100 MJ |
| Pumping both into one tank consumes | **12 MJ** |
| **Mix parcel `M-0071` has** | **212 MJ** |
**Both products of the process now name `M-0071`.** A buyer who takes both takes on 212 MJ, once.
**Now draw 10 kg out of that 100 kg tank, at a pump consuming 3 MJ.**
| | |
|---|--:|
| `M-0071`'s share for 10 kg of 100 kg | 21.2 MJ |
| The drawing-off | **3 MJ** |
| **The child parcel has** | **24.2 MJ** |
**A mix or a split that consumes nothing adds nothing.** The ordinary rule returns zero, so no exception is written for it.
**And the pollution from running those pumps does not ride the parcel.** It stays on whoever ran them, permanently (§3.4, line 1). The energy consumed and the pollution released are two separate lines on the debit vector (§3.3), and neither is inside the other.
##### A split is not joint production, and the two divide differently
| | **Joint production** | **A split** |
|---|---|---|
| The case | One process, **different** outputs — petrol and asphalt | One parcel, **the same** substance, in parts — a tank into drums |
| Was anything divided? | **No.** The energy was spent entirely on both | **Yes.** The parcel was physically divided |
| The rule | **Nothing is divided.** Every output has the whole process cost against its own mass, and a ledger walk unions them | **The parcel's debit vector divides by mass, per dimension, before collapsing** (§3.3) |
| Why | There is no fraction to find (§2.8) | **Mass is a physical trace, so the split is measured rather than declared** (§2.8) |
##### One holding with parts of several co-products
> **For each parcel, a holding has the parcel's cost times the largest mass fraction of any one co-product, among those that passed through it.** The pieces of one co-product add before the largest is taken. What the holder has consumed stays in the count permanently. Conformance row 10i.
###### An example, with the numbers
**The seven-step steer above, with 20 hours of labour. The hide leaves at step 2, after 5 of the 20 hours. The beef passes all seven steps.** *(Illustrative digits.)*
| The holding | Steps 1–2, 5 h | Steps 3–7, 15 h | It has |
|---|--:|--:|--:|
| 10% of the beef and 10% of the hide | 0.1 × 5 | 0.1 × 15 | **2.0 h** |
| 10% of the beef and 50% of the hide | 0.5 × 5 | 0.1 × 15 | **4.0 h** |
| 10% of every co-product | 0.1 × 5 | 0.1 × 15 | **2.0 h**, a tenth of the steer |
**In plain words: a tenth of a whole steer has a tenth of the steer.** Treating the parts as independent draws instead gives 3.65 h for that row, and ten such bundles would hold 1.83 steers.
**The largest fraction is taken step by step, not once for the whole process.** In the second row the hide's 50% reaches only the two steps it passed through.
**And consumption never escapes it.** Someone holding 50% of the hide eats 50% of the beef, then sells the hide. They still have 0.5 × 20 = 10 h of debit, which is what eating half the beef costs. Counting only what is held now would leave them with nothing for it.
**The rule needs no exception.** A fraction of 1 on every path is the union rule, and a single path is the split rule. Checked against both chain cases, including the refinery on real DOE energies: `06-simulation/fractional-holdings/RESULTS.md`, 10 self-tests.
##### What is left when identity is still not resolvable
> **That is a missing record, not an unknowable fact.**
##### The records this needs
#### What stops a producer understating
> **A step-passage claim is checked by a mass record made on a different path, at a boundary that the claim crosses, by an instrument that the producer does not control** (§4.3, §4.4).
#### One thing the cost may never do
> **Cost may not follow demand or desirability.**
#### Four things that follow
### 3.9 The books never balance — and must not
> **What the 1,380 h/yr figure is, and what it is not.** It is today's median US consumption: the hours of other people's work that a median American adult's yearly consumption takes, whoever takes them on.[^median-lifestyle] It is one reading, in the same way `F` = 10 h/day is one reading. It is not a fact about any one person's ledger.
>
> **How much of it lands on a ledger depends on the network's essential list.** Care on that list adds no debit to the person who receives it (§4.2, §4.5). Schooling and other services on a list come off in the same way. How many hours come off is each network's own count, because it depends on the case. A breathing machine that a patient takes home is a thing with a hand-off of its own (§2.6). An X-ray machine is a tool, and it stays with the people who hold it (§4.5).
>
> **It is not the essentials basket `E`** (§5.3). It describes what Americans consume now, including care that is excessive and care that is missing. What an adequately provided person needs belongs in `E`.
### 3.10 End-of-life, recycling, and product-as-pollution
### 3.11 Land is not owned; a building has a remediation debt
> **Every structure has a *remediation debt* — the cost to restore its bounded space to its natural state** (strip lead paint and contaminants, remove the foundation and buried piping, refill the excavation, restore native soil and wildlife). It is a property-debit on the structure's holders, weighted by the stock/remediation rule (§3.6), and it behaves like the end-of-life debit of §3.10: it is only discharged to zero by actually remediating the space.
## 4. What a trust network does
### 4.0 What a trust network is, and what this section covers
> ### 📦 A TRUST NETWORK HAS NO SET SIZE
>
> **A8 is about who may change the rules. It is not about how big anyone is.**
>
> A trust network may cover one valley, one trade, one country, several continents, or the world. **Nothing in these documents fixes the size of a network, and nothing should.** Size is one more dial under §2.9, and the accounting is identical at both ends of it.
>
> **One place in this document depends on that.** §4.8 expects networks to federate and merge toward a single network over time, rather than settling into separate regional systems.
>
> **The `24 ÷ F` bound is not a second example of it.** That bound describes one network's own books and says nothing about any wider set of networks, because networks do not trade with each other and no book is ever added to another (§4.0, §5.5).
>
> **Where this document does mean somewhere geographic**, it is describing a *physical* thing handed to a *physical* person: a butcher's queue for a scarce cut (§3.8, §5), or a village served by one generator (§3.4). A scarce object has to be given out somewhere. That is a fact about the object, not about the network.
#### The words this section uses
| Term | What it means |
|---|---|
| **Trust network** | The organisation that keeps the books. It records material flows, checks the arithmetic, estimates what it cannot observe, and publishes its methods so other people can re-run them. |
| **Subscriber** | A person who holds an account with a trust network. |
| **Event log** | The permanent, append-only record of what happened. Every position is computed from it, and none is stored (§3.1, A6). |
| **Estimate** | A figure computed from a published method, where no direct record exists. |
| **Record** | A figure taken from an observation or an attestation. **A record always beats an estimate** (§4.4). |
| **The baseline credit**, written `F` | The number of hours a day a network counts as the work of keeping a human being alive. **The network chooses which activities count and how many hours each takes** (§5.1). |
| **ρ** ("rho") | The network's debit tolerance — the multiplier in the consumption gate `D ≤ ρ·(C + P)`, defined in §2.5. |
| **IC-7** | The integrity check that stops any account claiming more than 24 hours of activity in 24 hours. |
#### Three facts that shape everything below
#### What this section covers
| | |
|---|---|
| **4.1** | It gives each person one account. |
| **4.2** | It decides what counts as evidence for each kind of work, and publishes that. |
| **4.3** | It checks claims, and chooses how hard to check. |
| **4.4** | It estimates what it cannot see, and says how much that is. |
| **4.5** | It credits work. |
| **4.6** | It carries what people want made. |
| **4.7** | It publishes its own workings, and settles disputes. |
| **4.8** | It takes people in, it merges with other networks, and it can end. |
### 4.1 It gives each person one account
> **1. Inside one trust network, one verified human holds exactly one account.**
> **2. Participation is voluntary. Coverage is not.**
> **A non-participant can neither draw on their estimated position nor be charged for it.** The estimate is a statement about material flows in the world. It is not a claim on the person, and the person has no claim from it.
#### Accounted, and realizable
> **Everyone is accounted. Only subscribers are realizable. Participation is the act of turning an estimate into a record.**
#### One person may hold an account with more than one network
##### An example, with the numbers
**Both figures are correct.** Each network read the same two physical facts, eight hours worked and one human alive, through its own settings.
> **The two figures cannot be added, and §4.2 says why.** They come from different weighting models, so they are not in the same unit. No account holds 30 hours, and IC-7 was not breached, because IC-7 applies to each account on its own.
**A purchase clears against one set of books only.** If the seller accepts Network A, the consumption gate `D ≤ ρ·(C + P)` is checked against A's figures and the event is recorded in A's log. Network B never sees it. The same purchase may clear on one network and be refused on the other, because the two use different baseline credits and different values of ρ.
**Where a network's records are partial it publishes a coverage figure saying so, and where a subscriber leaves activity undisclosed the network estimates it and errs against them** (§4.4). The gap is measured and declared rather than hidden.
### 4.2 It decides what counts as evidence, and publishes it
> **A trust network publishes, for every kind of work it credits, what evidence that work requires. That published set is its contract with the subscriber. A network should therefore never credit a kind of work it cannot get evidence about.**
##### An example, with the numbers
**B is not being judged and B is not being punished.** B knew the rule before starting, because the network published it.
**Now change the network instead of the person.** A network may accept a different record of the client's agreement, such as an order signed before the work began. It writes a rule for that case. Once the rule exists, a translator who holds such an order and the finished text is credited 20 hours. No rule can credit a service that nobody asked for (§4.5, §4.6).
#### What the evidence usually is, by kind of output
| Output | How it is verified |
|---|---|
| **Goods** (matter or energy) | **The hand-off.** The receiver accepts possession, and the debit that rides with it, which attests that the goods exist (§4.5). |
| **A service** (often with no physical output) | **A receiver who asked for it confirms** that it happened. The confirmation is also the consent that puts the hours on that receiver (§4.5). One confirming receiver is enough. |
| **Enrichment** (intangible work, such as teaching, writing or performing) | **Where it is given to other people, a receiver who asked for it confirms**, as for a service. A violinist who plays alone has given no concert. For other enrichment, evidence that the work happened, under the network's published rule. §2.3 gives an example of such a rule, for study. |
| **Self-care** (the work of keeping yourself alive) | **Proof of life.** A verified living human demonstrably maintained itself. This is statistical, and it costs almost nothing to check. **Any contact with the network is proof.** The baseline credit is given at a contact, for every day since the last one: 7 days with no contact at `F` = 10 is 70 hours at the next contact (§2.3). |
| **Essential care** (work that continues another person's life) | **The network's published rule for that kind of care.** The receiver does not have to confirm it. Where the receiver cannot confirm, a second witness does (below). |
#### Essential care is a published list
> **A network that counts some care as essential publishes the list, and an evidence rule for each entry on it.** The baseline credit is published the same way: named activities, each with its own rule (§5.1).
##### Why each entry needs evidence, with the numbers
| | Credit a year | New debit a year | Change in what each may take on |
|---|--:|--:|--:|
| Honest, baseline credit only | 3,650 h | — | — |
| The pair, with the 14 hours on the essential list | 8,760 h | 0 h | 0.330 × 5,110 = **+1,686 h** |
| The pair, with the 14 hours counted as any other service | 8,760 h | 5,110 h | 1,686 − 5,110 = **−3,424 h** |
##### An entry may be one figure for a whole kind of care
###### An example, with the numbers
**A network with `F` = 10 h/day publishes 6 hours a day for the care of a child under 5.** A parent has one child aged 3, and works 4 hours on that day. *(Illustrative digits.)*
| | Hours |
|---|--:|
| The parent's baseline credit | 10 |
| Care of the child, as one figure | 6 |
| Other work | 4 |
| **The parent's credit for the day** | **20** |
| Added to the child's debit by the care | **0** (§4.5) |
**The evidence is that the child exists and is in the parent's care**, from a second witness (above). It is not a log of meals and baths.
> **A figure with no record of the acts has one check only, which is its evidence rule.** Two carers who each claim the whole figure for one child is the case that a network's limit has to cover. At ρ = 0.330, 6 credited hours a day with no debit beside them add 0.330 × 6 × 365 = 723 hours a year to what a carer may take on.
> **The list is a lever.** A network that calls every service essential takes all service hours off its subscribers. This is the same lever as a generous baseline credit: another network re-computes the claim through its own rules, so the credit cannot be exported (below). That check depends on a way to verify a claim without showing a whole history (OP-22, minimum audit disclosure).
#### A network never converts another network's figures into its own
> **This is comparison, never conversion. Nothing is exchanged between models, and each party re-reads the same physical log through its own weighting.**
> **Left to each network.** To calculate a claim again, a counterparty must see what it is drawn from, and personal ledgers are private (§4.7). The check on a lax network is as strong as the network's way to prove *"this pledge is drawn from X hours recorded under weighting model M"* without showing the history (OP-22, minimum audit disclosure).
#### What subscribing discloses, and what it does not
> **Whatever a subscriber puts into the accounting is open to the network that keeps it. Whatever they keep out was never in the accounting at all.**
| Not this | Because |
|---|---|
| *"A subscriber discloses everything they do"* | **§4.4 names five legitimate cases of not recording** — subsistence, gifts, barter, output held back for the money economy, and produce listed with two networks. **Produce you do not enter cannot be sold on the network, and that is the only cost** |
| *"Every network runs the same transparency"* | **How much anyone other than the network can see is the network's own dial** (§4.7). A single global setting would be the central authority A8 forbids |
| *"Auditable therefore means checked independently"* | **It does not.** Reading a plant's own flow sheet is still reading the plant's own record |
> **Transparency and independence are different things, and this section supplies only the first.** A record can be completely open and still unable to contradict the fault that made it. A check that compares a thing to itself can find a mistake and cannot find a hole. What defeats a self-serving claim is a record made on a different path — the power bills, the intake weights, the counterparty's own receipt.
#### What a published rule does not do
### 4.3 It checks claims, and chooses how hard to check
| Rung | How an event is established | What it needs | Its weakness |
|---|---|---|---|
| **1 — people vouch** | Humans who were present confirm it, with several signing off | Nothing at all. This works in any village on Earth today. | People can agree to lie together |
| **2 — reputation and stake** | Verifiers stake their standing, and the pattern of attestations is audited across a social graph | A social graph, and auditors who are credited for auditing | The hard rung. It is expected to grow rather than be designed in advance |
| **3 — instruments** | Sensors, and signed tamper-evident records, establish the physical event | Meters, scales, cameras, telemetry | Whoever controls the instrument controls the answer |
| **4 — continuous machine tallying** | Software tallies the whole logistical record without being asked | Far more than exists today | Speculative |
> **Every rung must produce records that every other rung can read, and the system must degrade downward without breaking. A region using instruments and a region using a notebook must be able to trade.**
#### Climbing the ladder makes checking cheaper, not dearer
##### An example, with the numbers
| Rung | What checking costs for the season | Its share of the 10 hours in a sack |
|---|---|---|
| **1 — the receiver signs for what they take** | 0 h, because this is the trade itself | **0%** |
| **2 — the network samples and checks the method** | about 2 h of desk work | **0.02%** |
| **3 — a scale on the loading dock** | about 0.5 h, which is calibration only | **0.005%** |
**Read the last column downward. Checking gets cheaper per unit as you climb.** A network audit is cheaper per sack than a person watching sacks, because it works on totals and cross-checks rather than on individual items. The full table, including rung 4 and the measured cost at which the whole approach would fail, is in [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).
> **A large checking cost is a warning sign, not a design to accommodate.** No honest process spends a large fraction of its output on keeping records about itself. A network seeing such a figure should audit the producer rather than redesign the ladder around them. Worked, with the measured threshold: [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).
**A rung costs a network different hours in different places, so the figure is the network's own and is not fixed here.** What Aequitas requires is that the figure be published beside the rung, as a sampling rate and a periodic cost, and never as a charge per transaction. A network that states its rung without stating its price is asking to be trusted rather than checked.
#### A second record only helps if it can disagree
> **A second record needs two properties, and most people ask for only the first.**
>
> **Independence.** The fault that hit the first record did not reach the second, because the two were made on different paths.
> **Expressiveness.** The second record is *able* to hold a value that contradicts the fault.
> **Test expressiveness first, and independence second.** The two cost different amounts to establish. Expressiveness is a property of one record on its own — can this instrument ever emit a value that contradicts the first? You answer it by reading the instrument. Independence is a claim about the relationship between two records, and establishing it means tracing how each was made and showing the same fault could not reach both. That is testimony, and it is dear.
>
> **So run the cheap test first, because a record that fails it cannot be rescued by any amount of independence.** The example below fails on expressiveness and never on independence, and that is the ordinary case rather than a special one.
##### An example, with the numbers
**Then weigh the actual pile in the actual barn. The records say 2.0 kg and the scale says 0.0 kg, so the check fires.**
> **What defeats a balanced lie is physicality, not independence. Matter does not agree to be counted twice.**
**This is why the outside total used in §4.4 is a physical measurement rather than a second set of books.** The full worked table is in [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).
> **What it does not do.** Rung 3 does not remove trust. It moves trust from the ledger to the instrument. An attacker who controls the scale wins completely, and nothing further along the chain can tell. A rival can calibrate a scale again, and cannot calibrate a lie again.
### 4.4 It estimates what it cannot see, and says how much that is
#### A record always beats an estimate, and never the other way round
> **A record replaces an estimate. An estimate may never replace a record.**
#### Records are annotated, never deleted
##### A network publishes how a correction is asked for
> **A trust network publishes a procedure for correcting records. Aequitas requires the procedure to exist and to be readable before anyone joins. It does not say what the procedure is.**
| | What it is |
|---|---|
| **A mistake** | The record describes the right event and gets a quantity wrong |
| **Bad data** | The instrument, the method or the source behind the record was faulty |
| **Fraud** | The record describes an event that did not happen |
| # | What must hold | Why |
|---|---|---|
| **1** | **The procedure is published, and is readable before a person joins.** | This is §4.2's rule applied to correction: a network that will not say in advance how a record is challenged is asking to be trusted rather than checked. |
| **2** | **It says who may raise a correction, and on what evidence.** | A route only the network can open is not a correction procedure. |
| **3** | **It says what happens to the record while the correction is open.** | A contested record is still being read. **The append-only rules above govern the outcome and say nothing about the interval.** |
| **4** | **Every correction is dated, attributed, and appended.** Nothing is deleted and nothing is edited. | The paragraphs above, stated as an obligation on the procedure rather than on the record. |
#### How much of a region's output the books did not see
> **R = N − Y**
>
> **N** is the independently known total for the whole area being described, such as agricultural statistics, trade data, or a satellite survey.
> **Y** is what the measured producers actually recorded.
> **`R` is the leftover. It is computed, published whole, and divided by nothing.**
> **Condition 2 is not a formality. On the project's own worked case, skipping it made the unmeasured pool look three times larger than it was.** The full case is in [`../01-wiki/estimation-engine.md`](../01-wiki/estimation-engine.md). It is conformance requirement 14a.
#### The leftover is never divided by a count of producers
> **`R` is not shared out across the producers a network happens to know are missing. There is no per-head slice, and no network may report one.**
#### The estimate for a producer who has not joined
> **The model is computed over the leftover, never over the whole population.**
##### An example, with the numbers
| | |
|---|--:|
| `N`, the valley total | 88,000 t |
| `Y`, what the eighty recorded | 82,000 t |
| `R`, published whole | 6,000 t |
| The leftover's rate over measured land, 6,000 ÷ 5,000 | 1.2 t/ha |
| A farm that did not subscribe | Its measured land | The production model's estimate |
|---|--:|--:|
| The largest | 600 ha | 600 × 1.2 = 720 t |
| The smallest | 100 ha | 100 × 1.2 = 120 t |
| The other eighteen | 4,300 ha between them | 5,160 t between them |
| Total | 5,000 ha | 6,000 t |
**What it does not do.** A producer who declares half of their real land returns the estimate to 1.33 times the truth. Honest noise in the land readings moves it little: a factor of 0.96 at 50% noise.[^residual-denominator]
**Left to each network.** A network publishes its register of land as a number that nobody has audited (OP-28, residual denominator).
**A producer who joins** gets the model's figure for every period they leave undisclosed, and replaces it with records for every period they document.
#### Unsubscribed, and unrecorded
> **The two are independent. A subscriber can have unrecorded output, and most will.**
#### Choosing not to record output is legitimate, and the discipline already exists
| The case | What is happening |
|---|---|
| **Subsistence** | A farmer feeds themselves and their farmworkers from part of the harvest, and records none of it (§3.2) |
| **Gifts** | Handing a thing to somebody outside the system is not an event, so no record is made. Giving a thing to somebody inside it, with no hand-off recorded, is the same case. The debit stays with the giver (§2.6, rule 3) |
| **Barter** | No hand-off is recorded on this network, so this network never sees it |
| **Output held back for the money market** | **During adoption this is the common case.** A producer keeps most of their output for the ordinary currency economy and puts a slice on a trust network (§4.8) |
| **The same output offered on two networks** | A producer lists produce with two networks so it has a better chance of finding a buyer. **A transaction lands on exactly one network and the seller picks which** (§4.0, fact 2) |
> **The discipline needs nothing added to it: produce you do not enter into the network cannot be sold on the network.** Withholding output is withholding it from your own buyers, and that is the only cost.
#### A figure built from two incomplete readings needs a label, and the label must be earned
> **That holds for a count. It does not survive a subtraction.**
##### An example, with the numbers
**Same figure, same incompleteness, opposite labels.**
**So a derived figure is published as an interval and has one of three labels.**
> **`R ∈ [N_L − Y_U, N_U − Y_L]`**, where `_L` and `_U` are the low and high bounds on each operand.
| Label | When it applies |
|---|---|
| **`floor`** | A stated directional argument exists about **each** operand's blind spot, and it puts the true value above the published one. |
| **`ceiling`** | The mirror case. |
| **`not identified`** | **The default.** Either blind spot has no defensible direction, so the interval is published and neither label is. |
> **A `floor` label is earned by the arithmetic that produced the figure. It is never inherited from the fact that some input was incomplete.**
**`not identified` is where every derived figure starts.** A label is promoted onto it by an argument. The same rule governs the coverage percentage below, and every future figure of the same shape.
**The label is required.** A producer who marks which part of a figure is modelled shows a rival where to aim. In a run with 20 producers, a lone labeller among 19 rivals lost trade (3.60% of it against 5.02%), so a voluntary label did not get started. A required label held.[^honest-label]
#### Why the outside total has to be a physical measurement
> **Ask this about any check and you will know at once what it can find. Does this check compare two things made on separate paths, or does it compare a thing to itself?**
| Flow | What sees a gap in it |
|---|---|
| One account to another | **The counterparty.** A hand-off has two sides, so a one-sided omission dangles on the other party's record. |
| An account to the commons | **The reservoir.** Measured depletion or accumulation, minus the sum of recorded flows. |
| A chain with no recorded connection to anything | **`R = N − Y`.** Nothing is shared, so only an independent total can see that anything is missing. |
#### The leftover is charged to nobody
> **The leftover is computed, published, and left unassigned. It is debit on no account. When an unmeasured producer joins, their share is traced back from records that already exist and assigned to them, because they are the party who caused it. Until they join they cannot transact inside the network at all.**
> **The reason, in one line: a residual proves that activity is missing; it does not prove whose.**
>
> **Conservation arithmetic establishes that `N` exceeds `Y`. It cannot say which producer the difference belongs to.** Any rule that spreads the difference across the producers a network happens to know about is an allocation heuristic, and a heuristic is not a witness. Joining is the witness: it supplies the records that bind a share to a principal.
#### The leftover, and the third line of A4
> **An attribution witness is a record that binds a share of the leftover to a named principal.**
| | Is it a witness? |
|---|---|
| **A producer joins**, and their share is traced back from records that already exist | **Yes.** It names a principal |
| **Conservation arithmetic**, `R = N − Y` | **No.** It establishes that activity is missing and never says whose |
| **A heuristic** spreading `R` across the producers a network happens to know about | **No.** Two worlds differing by a factor of 1.21 hand one network identical books |
> **What the wording does not do.** It obliges nobody to go looking for the witness. A network that resolved nothing would satisfy A4 forever by holding everything unassigned. The pressure to resolve sits outside the axiom: joining is the only way a dark producer can transact at all (below), and §3.7 names the two parties with a private interest in the audit of extent — the instrumented producer, harmed when undocumented produce prices too cheaply, and the dark producer themselves. A4 states what conformance is. It was never the thing creating the incentive.
> **The coverage figure is `Y ÷ N`, so it has the subtraction problem in its own form.** A blind `Y` understates coverage, so the books are better than they say. A blind `N` overstates it, so the books are worse than they say — and that is the direction which flatters the network. The same three labels apply, and `not identified` is the default. A network publishing a bare percentage with no direction on it is publishing a number nobody can use.
#### When a person joins, their position is reconstructed back to their birth
> **The reconstruction runs on both sides. The debit and the credit are both rebuilt.**
##### An example, with the numbers
**What a rebuilt childhood holds.** Three rules decide it.
| What happened in childhood | Whose debit | The rule |
|---|---|---|
| The child bought a thing themselves | **The child's** | A debit is taken on by a person's own act (§2.7) |
| A carer gave the child food, clothes or a home, with no hand-off recorded | **The carer's** | A gift that is not recorded stays with the giver (§2.6, rule 3) |
| A carer fed, washed and taught the child | **Nobody's.** The carer is credited | Work that continues a person's life adds no debit to that person (§4.5) |
**So the hours a person consumed as a child are mostly on the people who raised them.** What a person later gives to children of their own is theirs in the same way.
**A person joining at forty arrives with roughly 146,000 hours of estimated credit. Their estimated consumption is at most 40 × 1,380 = 55,200 hours.** That is the upper case: it counts every year of childhood on the joiner, at the adult rate. With nothing before age 18 counted on them, it is 22 × 1,380 = 30,360 hours. A real joiner sits between the two.
> **Whether joining is a windfall for a median person depends on `F`, on ρ, and on how much of their childhood was given to them.** The sums below use the upper case. A joiner at forty arrives with `C` = 40 × 365 × `F` and `D` = 55,200 h, so what they may still take on under the consumption gate when they join is `ρ·C − D`. It is positive when `ρ·F` exceeds the break-even, the value at which a year of baseline credit, `ρ·F·365`, balances a year of median consumption, 1,380 h: 1,380 ÷ 365 = 3.78 hours a day. At `F` = 10 and ρ = 1.2 it is 1.2 × 146,000 − 55,200 = +120,000 h. The people for whom a full reconstruction is costly are those whose lifetime consumption exceeded their lifetime contribution.
**At the US method, the ρ values at which the consumption gate rations are below that break-even.** With every year of childhood counted on the joiner, a median joiner at forty is over the consumption gate: by 7,020 h at `F` = 10 and ρ = 0.330. With nothing before age 18 counted on them, they are 8,622 h inside it. The restriction reaches non-essentials only (§5.4).[^joiner-margin]
**The estimate is the default, and evidence is voluntary.** A person supplies whatever narrows it — where they were born, how long they lived in each place, which jobs they held, how far they commuted, which vehicles they owned — and accepts the estimate for every period they leave undisclosed. Nothing is compulsory, and evidence moves the figure in either direction, which is why people supply it.
**Details may arrive years later and the position re-derives.** No new machinery is needed, because a position is computed from the log and never stored (A6).
**Three conditions, and without any one of them this breaks.**
> **Why the two sides are not treated alike, and it is not a preference.** Over-estimating somebody's debit consumes nothing — it lowers what they may take on by an amount they were not using. Over-estimating their credit lets them take on real consumption on the strength of a guess about production. The two errors are the same shape and have opposite consequences, which is why a position only starts acting on what a person may consume once observation has replaced the estimate (A7).
> **Credit is issuable backwards, and this is where that happens.** When a person joins, their earlier real contributions enter the record at the dates they occurred, not at the date they joined.
> **Subsistence is exempt and must stay exempt.** The baseline credit is not an estimate. It is credit for a lived day, counted at the network's published durations and attested by proof of life (§4.2, §2.8). So condition 2 never reaches subsistence, and a person who cannot document a life is not thereby impoverished by this rule.
**Two rules still hold.** A non-participant is never charged for an estimated position, and nothing is charged until they join, which is voluntary. And §3.6's rule that a revision never invalidates a completed act still holds, because acts before joining were never gated by any network, so no permission is being withdrawn.
> **Left to each network.** A whole-life record is a dossier: birthplace, every residence, employment history, commuting distance, vehicles owned. Disclosure is voluntary, but the incentive runs toward disclosing. So §4.7's split of public market data from private personal ledgers has to hold across a lifetime (OP-22, minimum audit disclosure).
### 4.5 It credits work
> **There is one credit. It is time spent by a person, recorded as material flow. Everyone earns at the same rate, and therefore influences at the same rate.**
#### Who takes on the hours of a service
> **A person takes on a service's hours only when the service is not essential and they asked for it.**
##### An example, with the numbers
| The service | The worker is credited | Added to the receiver's debit |
|---|--:|--:|
| A barber cuts the hair of a customer who asked, 0.5 h | 0.5 h | **0.5 h** |
| A plumber repairs pipes that the holder asked them to fix, 2 h | 2 h | **2 h**, shared with later holders by holding time |
| A surgeon operates on an unconscious accident victim, 3 h | 3 h | **0 h** |
| A paramedic keeps a crash victim alive, 1 h. This is essential care | 1 h | **0 h** |
| A surgeon does cosmetic surgery that the customer chose, 2 h | 2 h | **2 h** |
| A doctor treats a patient who asked, 1 h, in a network whose list counts that care as essential | 1 h | **0 h** |
| The same hour, in a network whose list does not | 1 h | **1 h** |
| A stranger paints a fence unasked, 6 h | 0 h (§3.2) | **0 h** |
**What a carer or a hospital uses up in essential care stays with them.** The supplies used on the unconscious patient were goods the hospital held, and the hospital used them up. They stay with its members, divided by the hours each worked (§3.5). Medicines that a patient takes away are a hand-off like any other (§2.6).
> **Essential care has a material debit of its own, and the person who receives the care does not take it on.** Pledges are what let the carers take it on (§4.6). Care that people do not pledge for is hard to staff.
**Which services are essential, and what counts as asking, is each network's published rule** (§2.9, §4.2).
##### One service, many receivers
> **The receivers of one service take on what the event itself used up, divided among the tickets in equal parts.**
| | The rule | Why |
|---|---|---|
| **What is shared** | The work and the materials that the event itself used up. **The performer's practice, the cleaning done before, and the building are left out** | A cost reaches a unit only if it was used up producing that unit (below) |
| **How it is divided** | In equal parts, one for each ticket | A ticket is a record, and each ticket is one equal part by contract (§2.8). The divisor is tickets. It is never a count of people whom nobody recorded (§4.4) |
| **When the debit lands** | When the work is done. **Buying a ticket adds 0 hours** | The ticket is the consent. The debit is the work (§2.7) |
| **A holder who stays at home** | Carries their share | They consented, and the work was done for them |
| **A cancelled event** | Each ticket has its share of the work already done: ticketing, advertising, cancelling | Only work that was done exists to be shared |
| **A person who hears it with no ticket** | Carries nothing, in a park or outside a festival fence | They agreed to nothing (§2.7) |
###### An example, with the numbers
| The case | Total | Tickets | Each ticket has |
|---|--:|--:|--:|
| A full house | 120 h | 1,000 | 120 ÷ 1,000 = **0.12 h** |
| A larger venue, with more ushers | 200 h | 5,000 | 200 ÷ 5,000 = **0.04 h** |
| A low turnout | 120 h | 100 | 120 ÷ 100 = **1.2 h** |
| Cancelled after 10 h of ticketing and advertising | 10 h | 200 | 10 ÷ 200 = **0.05 h** |
**In plain words: the tickets always add up to the cost of the event, and never to more.** A 1-hour lecture to 500 people who asked for it puts 1 ÷ 500 = 0.002 hours on each, and 1 hour in all. One receiver is enough. With one ticket, the whole cost is that person's.
**The size of a share is not known when the ticket is bought.** A low turnout makes each ticket heavier: 1.2 hours against 0.12 hours above. Consent is to the act and not to the figure (§2.7), so the debit lands on the night, including on a holder who is over the consumption gate by then. The terms of a ticket are for the trust network and for contract law. Whether the consumption gate is also read when the ticket is bought, against an estimate, is the network's rule.
> **An organiser can record practice, cleaning or upkeep as hours of the event.** Its members then move their own operating debit onto the audience. The check is a record made on another path: the dated work records, read against the date of the event (§3.8).
#### Training is paid when it happens, and never charged to anyone later
> **Nothing is charged downstream.** A person who asks for care that their network does not count as essential takes on the doctor's time and the materials the treatment used up (above). The doctor's education is not in that figure. It was underwritten up front, by the people who wanted doctors to exist.
##### The general rule this is the first case of
> **A large up-front cost with a diffuse benefit stays where it is incurred, and cushioned at that time by the backing of the people who pledged for it. It is never charged onward to whoever happens to consume the result.**
> **What it does not do.** A first-time creator attracts no pledges. The path is to make small work with no pledges, gather feedback, and then attract pledges.
#### The making of a durable asset is shared by how long each person held it
> **A carrier moving goods takes no share of their making.** A haulier holding 1,000 toasters for two days did not make them. Transit adds only the carrier's own transport debit. Without this rule, the supply-chain model of §4.6 would quietly load the making of a toaster onto the truck driver.
##### The rule people attack most, with the numbers
> **A4 (no externalities) still holds.** Every hour is on a ledger. A4 requires that; it never required the ledger to be the product's (§2.2). Charging a beef buyer for the barn is the same error as charging a ring buyer for the pollution of the mine's fuel, which §3.4 already refuses. One rule, two directions.
> **What it does not do.** Two producers of the same good, one with a 20,000-hour barn and one with a 2,000-hour shed, publish the same figure per kilogram. A buyer comparing those figures cannot tell them apart, because a unit's figure answers *"what did this unit consume?"* and never *"what does this producer's whole method cost?"* What disciplines the barn is the builder's own consumption gate, not the label on the beef.
#### Not all work is capturable, and the system does not require it to be
> **Much of what people do, they do to entertain themselves and each other. The system does not need to capture it, price it, or credit it, and attempting to would be both futile and grotesque.**
#### Work nobody can observe
> **Mechanism 2 works inside a published rule (§4.2).** Cautious weighting decides how much a claim weighs inside a rule the network has already published. It never stands in for a rule that was never written. A network weighting a whole class of real work near zero has written the wrong rule, or has failed to write one.
### 4.6 It carries what people want made
#### Feedback is not credit, and never converts to it
> **Feedback is non-convertible because it was never credit in the first place. There is nothing to firewall.**
#### Pledges and signals, told apart by one test
> **Is it paid for, one hour for one hour, from credit the person already earned?**
| | **A pledge** | **A signal** |
|---|---|---|
| Says | *"I authorise this work"* | *"I want this to exist"* |
| Drawn from | **earned credit, one hour for one hour** | nothing |
| Rate | **A finite lifetime budget, equal to lifetime earned credit, spent once** | Many per hour earned, or unbounded |
| Permanence | **Permanent and non-revocable** | — |
| Looks like | Crowdfunding, commissioning a task, choosing a GP | Likes, ratings, applause |
##### What a pledge names, and when it becomes backing
> **A pledge names a person, or it names the criteria under which a person will be named.**
>
> **Until a person is named the pledge is uncommitted, and it backs nobody.**
> **Once a person is named the backing is committed, consumable, and unchangeable.** Whoever fulfils the pledge's conditions gets the backing.
| What the pledge names | When it becomes backing |
|---|---|
| **A person** — anyone, **including the pledger** | **At once** |
| **A fund, a cause, an initiative, an organisation** | **Only when it is distributed to named people.** Until then it sits in nobody's consumption gate |
| **Criteria that will name a person** — *"whoever mitigates harm from this task"*, *"whoever a panel judges to have solved this"* | **When the criteria name somebody.** If they never do, it lapses |
###### A pledge to a budget, with the numbers
| One member, with `C` = 80,000 h | `D` | `C + P` | `D ÷ (C + P)` |
|---|--:|--:|--:|
| Before the new season | 39,500 h | 80,000 h | 0.494 |
| With the equipment, and no pledges | 40,500 h | 80,000 h | **0.506**, over ρ |
| With the equipment, and 2,000 h pledged to her | 40,500 h | 82,000 h | **0.494** |
> **The one condition: criteria are published before the pledge is made.** §4.2 already requires a network to publish its evidence rules before anyone joins, and A8 already requires it to publish what it runs. A pledger choosing a fund is choosing a published rule, and a fund that changes its criteria after collecting pledges is visible on a public pledge ledger (§4.7).
##### A pledge is an act, and it requires consent
> **A budget cannot be manufactured.** It equals credit the pledger earned, and IC-7 caps an account at 24 hours of activity in 24 hours. To back somebody with a million hours you need real, verified humans who each lived a life. So concentration of backing is bounded by the population and nothing else, which §5.5 states.
#### Everyone alive holds some of this, simply by being alive
##### A standing pledge
> **A subscriber may make a standing pledge: one act that commits a stated share of their pledge budget, as it accrues, to published criteria.** It needs the subscriber's consent. A network may offer it, and may not apply it by default.
#### Recording is never gated. Verification decides when credit counts
##### For goods, the hand-off is the verification
##### For a service, the receiver's confirmation is the verification
| Work | It counts as credit when |
|---|---|
| Goods | A receiver accepts the hand-off (above) |
| A service that is not essential | A receiver who asked for it confirms it |
| Essential care, and self-care | The network's evidence rule is met. No receiver has to consent (§4.2) |
| Enrichment that the network has ratified, such as study | The network's evidence rule for that kind is met (§2.3, §4.2) |
> **A pair can fake a service.** A friend confirms 8 hours a day of concerts that never happened. The player gains 8 hours of credit, and the friend gains 8 hours of debit. The 8 hours are also 8 hours of pledge budget. The player may pledge them to themself, which adds 8 hours of backing, so the player's debit limit rises by 2 × ρ × 8 hours. At ρ = 0.330, what the pair may take on together changes by 2 × 0.330 × 8 − 8 = −2.72 hours a day. At ρ = 1.2 it changes by 2 × 1.2 × 8 − 8 = +11.2 hours a day. **The pair gain where ρ is above 0.5.** With no pledge the two figures are −5.36 and +1.6 hours a day. This is the wash trade registered as OP-1 (service → influence). IC-7 caps it at 24 hours a day. Where the network finds the fake, it supersedes the credit, and the backing that was drawn from it (§4.7).
##### Pledged work with no receiver earns the backing, and does not count as credit
> **Work that a pledge named, and that nobody asked to receive, earns the pledge as backing. The same work done for people who consented to it counts as credit, and they share its hours.**
###### An example, with the numbers
**In plain words: both mowers may consume about the same, because the consumption gate reads `C + P`. Only the city's mower gains pledge budget, which is the say over what gets made** (§5.5).
**What counts as consent to a city's services is a matter of local law** (§2.7, §6.4). A municipality may make a rule such as *"living in the area for more than a year"*, and each network decides whether it follows it. A person who benefits without consenting takes on nothing. A visitor walks on the clean street and shares none of its hours.
**A service on a network's essential list needs no receiver's consent.** A network whose list has the fire service credits the firefighters and adds no debit to anybody (§4.5).
**A free performance has no receiver.** Its performers and crew may still receive backing from a fund that people pledged to for free public performances, on the conditions that the fund published.
> **Two costs of this rule.**
>
> **Work on things held in common earns less say.** Over 40 years at 1,000 hours a year, the pledged mower has 40 × 1,000 = 40,000 hours less pledge budget than the city's mower. Whoever can gather consent, such as a city, turns work into a say. That is P4 (coordinator class), in one more place.
>
> **A pledge makes no new pledge budget.** The total budget in a network grows only through work that a receiver accepted, through essential care, through enrichment that the network has ratified, and through the baseline credit.
#### When a task attracts more pledges than it costs
#### What pledges do not decide
### 4.7 It publishes its own workings, and settles disputes
#### The market is public. Persons are private
> **Transparency here is split by level. Pledges, production quantities, hand-offs and the figures in the records of things are public. Individual people's positions are private.**
> **The narrow question this leaves is OP-22, and it is unsolved.** The bank analogy has one gap: there is no bank to hand validation to. An auditor must be able to see *something*. So the live question is not *"surveillance or privacy"* but "what is the least an auditor must see to check a claim without seeing a history?" Proofs that reveal nothing but the answer are the right shape. The precise set of what must be disclosed does not exist yet, and public pseudonymous events can be analysed to identify a person, which is the classic ledger-privacy problem.
#### How private, exactly, is the network's own choice
> **Each trust network sets its own privacy practice. Aequitas states the principles and does not dictate the implementation.**
#### What a network owes
> **To be trustworthy a network publishes every estimating number it uses, every method, and anonymised data covering all of its participants. A network that will not show its arithmetic is asking to be trusted rather than checked, which is the thing this system exists to stop needing.**
> **And this cuts against itself.** Anonymised participant data becomes more re-identifiable the more of it there is. Publishing more to earn trust also publishes more to identify people by. A network is choosing on that axis whether it means to or not.
##### "Funding" is not a budget. It is recognition
> **Funding, in Aequitas, is the recognition of an activity as creditable, by the people who asked for it.**
###### An example, with the numbers
| | |
|---|--:|
| The network's work that year | 500 × 2,000 = **1,000,000 h** |
| Each worker is credited | **2,000 h** |
| Each subscriber takes on | 1,000,000 ÷ 1,000,000 = **1 h** |
**In plain words: a subscriber takes on about 1 hour a year for the keeping of the books.** The size of that share is not known on the day a person subscribes. Consent is to the act and not to the figure (§2.7).
**The tools and buildings the network holds stay with its workers**, shared by holding time (§4.5). The pollution from what its workers use up stays with them too (§3.4, line 1).
**What *is* scarce is demand and verification.** A pledge says someone wants a piece of work done, and verification decides when the credit counts (§4.6).
##### A network's own founding
#### How a dispute resolves
##### An accounting system cannot leave every dispute open
| A dispute about | How it resolves | Needs a verdict? |
|---|---|---|
| **The physical record** — did 70 g of wheat actually move? | **Arithmetic.** The integrity checks recompute it. **This is not a dispute; it is an error, and recomputation says whose.** | No |
| **The weighting model** — what does a tonne of CO₂ cost? | **Nobody has to accept anyone else's model.** Each party re-computes the shared physical record through its own weights and decides for itself (§4.2). | **No** |
| **An estimate for something unmeasured** | Published method, and anyone can re-run it. The figure has its interval and its label, and better evidence supersedes it (§4.4). | No |
| **Fraud** — someone recorded events that never happened | **A finding of fact, made by the network.** Its own research supersedes the false records, through the correction procedure it publishes (§4.4). The finding is itself a dated record, and it can be challenged through the same procedure. | **Yes** |
> **A transaction never waits on a shared verdict.** Each side computes its own answer over the same physical record and decides whether to trade. Disagreement about weights does not block commerce. It means two parties read the same thing differently, which is a fact about models rather than a deadlock.
##### What correction looks like — nothing is reversed
> **The network supersedes the false credit records with its own research. No past transaction is reversed.** Superseding adds the better record beside the old one, and nothing is deleted (§4.4). It is the same act as superseding any weakly evidenced record with a better one.
| | The rule | Where it comes from |
|---|---|---|
| **1** | **The network supersedes the false credit records with its own research.** How it ranks evidence is its own published choice | §4.2, §4.4 |
| **2** | **Finding the fraud is the network's ordinary work.** The people who do it are credited for their hours whether or not fraud is found. The network's subscribers take on those hours, as they take on the rest of the network's work (above) | §4.3, §4.5 |
| **3** | **Correcting what the fraud caused is debit on the person who committed it.** Where a legal system that keeps its books in Aequitas spends time and materials on the case, those may land on them too | A4: a consequence is assigned to whoever caused it |
| **4** | **A thing handed on during its working life keeps the seller's holding-time share of its creation cost.** Only the material leaves with it | §3.2, §4.5 |
| **5** | **Backing that was drawn from the false credit falls with it.** A pledge is drawn in proportion from the credit that the pledger had not yet pledged. So each pledge falls by the share that it drew from the false credit, and the backing of the person it named falls by the same hours. This holds for a pledge to oneself and for a pledge to another person | §2.4 |
##### An example, with the numbers
**A network with ρ = 1.2.** A person's records show `C` = 50,000 h, `P` = 0 and `D` = 52,000 h. The network finds that 10,000 h of the credit describe work that never happened. Part of their debit is a boat they have held for 5 years: 6,000 h of material, and the 8,000 h that made it, all of it theirs while they are its only holder.
| Step | `C` | `D` | `ρ·(C + P)` | May still take on |
|---|--:|--:|--:|--:|
| Before the finding | 50,000 h | 52,000 h | 60,000 h | 8,000 h |
| The network supersedes 10,000 h of false credit (rule 1) | 40,000 h | 52,000 h | 48,000 h | −4,000 h |
| Correcting what the fraud caused takes 300 h of work and materials (rule 3) | 40,000 h | 52,300 h | 48,000 h | −4,300 h |
| They sell the boat; its 6,000 h of material leaves with it (rule 4) | 40,000 h | 46,300 h | 48,000 h | +1,700 h |
**Their share of the 8,000 h that made the boat stays with them.** It falls as the next holder keeps the boat, and settles at 5 years of the boat's 20-year life: 8,000 × 5 ÷ 20 = 2,000 h (§4.5).
**Had the network found 2,000 h of false credit instead**, the consumption gate would read 1.2 × 48,000 = 57,600 h against 52,300 h, and nothing need be sold.
**In plain words: the false credit comes off, the cost of correcting it goes on, and the person sells only as much as they need to get back within the consumption gate.** No fine is added. The correction debit is work that was really done.
**Three things follow.**
##### An example of backing after a finding, with the numbers
**A network with ρ = 1.2.** A person has 50,000 h of credit and has pledged all of it: 49,000 h to themself and 1,000 h to a neighbour. The network finds that 10,000 h of the credit describe work that never happened. That is one fifth of the credit, so it is one fifth of every pledged hour. *(Illustrative digits.)*
| | Before the finding | After the finding |
|---|--:|--:|
| The person's credit, `C` | 50,000 h | 40,000 h |
| The person's backing, `P` | 49,000 h | 39,200 h |
| The person's debit limit, `ρ·(C + P)` | 118,800 h | 95,040 h |
| The neighbour's backing from this pledge | 1,000 h | 800 h |
**In plain words: no part of the debit limit that came from the false credit is left.** 95,040 h is the debit limit of a person who earned 40,000 h and pledged it in the same way.
**What it does not do.** It does not protect a person who received backing from a pledger whose credit was false. The neighbour's backing falls by 200 h. What the neighbour took on before the finding stands.
> **One real load stays, and it is not a disagreement about weights.** Deciding whether a particular past task caused a particular later harm is a contested finding of fact wherever no physical trace exists. It goes to the existing recourse of courts and law.
### 4.8 It takes people in, it merges with other networks, and it can end
#### Joining replaces an assigned average with your real record
> **Not guaranteed.** That fixed joining costs do not favour large producers. The work of documentation is heavier for a small producer. Helping a person to join is credited work, and the network's subscribers take on its hours, not the entrant (§4.7).
#### There is entry, and there is no exit
> **Once records of a person exist they are never destroyed. They are only added to, including after that person's death.**
> **One consequence follows from all of this. Because deletion is unavailable, publicity is the only privacy control that exists** (§4.7). There is no falling back on erasure, so §4.7 has more to do. The full note, including the erasure-law reading, is in [`../01-wiki/permanence-and-death.md`](../01-wiki/permanence-and-death.md).
#### Networks federate by agreeing methods, not answers
> **Merging means agreeing every rule — the baseline credit, ρ, the weighting model, and how a human is identified — after which the merged network computes one answer from one log. Until they agree, each keeps its own book and neither is wrong.**
> **The expected trajectory is convergence.** Networks that federate are expected to keep federating and to merge over time, rather than settling into permanently separate regional systems. What that buys: one ledger per person, no coverage gaps at the seams, and no arbitrage between incompatible standards.
#### Trading across the money boundary
> **Goods cross the boundary. Standing does not.** Follow a wealthy person paying a hundred workers in money and selling the goods into Aequitas. The workers are credited their own hours, because credit records who was responsible. The financier worked none of those hours and is credited nothing. There is no channel from money to credit, at any scale. You cannot buy hours.
> **Left to each network.** To find whether a person hides behind a fake or borrowed membership list — claiming hours for people who did not work them, or leaving their own name off. That is a verification question rather than an accounting one. The accounting has no hole here; the identity layer still has to do its job.
## 5. Settings: the baseline credit, the debit tolerance and the disparity ceiling
### 5.1 What the baseline credit is
| Term | What it means |
|---|---|
| **The baseline credit**, written `F` | The hours a day a trust network counts as the work of keeping a human being alive. |
| **Trust network** | The organisation that keeps the books and sets `F` for its own subscribers (§4.0). |
| **ρ** ("rho") | The network's debit tolerance. The multiplier in the consumption gate `D ≤ ρ·(C + P)` (§2.5). |
| **`C`** | A person's cumulative credit — the hours of their life the books have recorded as work. |
| **`D`** | A person's cumulative debit — the material and energy the books have recorded against them. |
> **The baseline credit is credit for time a person spends on the activities their trust network counts as essential to staying alive.**
#### The evidence on sleep, and how a baseline credit is built from it
#### A worked baseline credit, with the numbers
| Activity | Hours a day | What it is (§2.3) |
|---|---|---|
| Sleep | **8.0** | Self-continuance. **This network recognises it**, and the hours credit like any other recognised hours |
| Eating and preparing food | **1.0** | Self-continuance |
| Washing and grooming | **0.5** | Self-continuance |
| Using a toilet, dressing, other bodily upkeep | **0.5** | Self-continuance |
| **`F`** | **10.0 h/day** | = **3,650 hours a year** |
### 5.2 The baseline credit follows from the axioms. It is not an allowance
> **A person who does nothing else is still doing that work, and the books record it because it happened.**
### 5.3 The value of the baseline credit is an economic setting, with a bound at each end
> **Set it too low and people cannot afford what they need. Set it too high and the books stop rationing anything. Finding the value that balances the economy is the network's job.**
#### The lower bound, with the numbers
#### What the essential list does to `E`
| The network's essential list | Narrow basket | Broad basket | Lowest baseline credit for the broad basket at ρ = 1.2 |
|---|--:|--:|--:|
| No service is on it, as above | 625 – 655 h | 935 – 965 h | 965 ÷ 438 = **2.2 h/day** |
| Care and schooling | 372 – 402 h | 595 – 625 h | 625 ÷ 438 = **1.4 h/day** |
| Every service in the basket: care, schooling, land transport, post and telecoms | 372 – 402 h | 523 – 553 h | 553 ÷ 438 = **1.3 h/day** |
#### The upper bound, with the numbers
| Baseline credit | Debit the baseline credit alone balances, `ρ·F·365` at ρ = 1.2 | As a multiple of a median lifestyle |
|---|---|---|
| 2 h/day | 876 h | **0.63×** |
| 4 h/day | 1,752 h | **1.27×** |
| 8 h/day | 3,504 h | **2.54×** |
| 10 h/day | 4,380 h | **3.17×** |
> **The consumption gate then stops binding on almost everybody.** `D ≤ ρ·(C + P)` still holds, but it is not the thing deciding who gets what. Where the economy can actually deliver that much, this is abundance and it is the intended end state (§3.9). Where it cannot, physical shortage is decided at the point of distribution instead — by a queue or a lottery (§3.8, §4.6) — and the accounting has stopped doing the work it was set up to do.
#### The band, measured
> **At the US production method the band is open at `F` = 10 and `F` = 14 on both essentials baskets. At `F` = 2 it is open on the narrow basket and closed on the broad one. What binds the upper edge is capacity.**
| `F` | ρ*(`F`) | `E_max` | As a multiple of a median **American** lifestyle | Lower edge, narrow | Lower edge, broad | The band |
|--:|--:|--:|--:|--:|--:|---|
| **2 h/day** | 1.017 | 742 h/yr | **0.54×** | 0.71 – 0.90 | **1.13 – 1.32** | Open narrow, **closed broad** |
| 6 h/day | 0.485 | 1,062 h/yr | 0.77× | 0.24 – 0.30 | 0.38 – 0.44 | Open |
| 10 h/day | 0.330 | 1,205 h/yr | 0.87× | 0.14 – 0.18 | 0.23 – 0.26 | Open |
| 14 h/day | 0.253 | 1,293 h/yr | 0.94× | 0.10 – 0.13 | 0.16 – 0.19 | Open |
| 16 h/day | 0.228 | 1,332 h/yr | 0.97× | 0.09 – 0.11 | 0.14 – 0.17 | Open |
#### What moves the edges
| What changes | What it does to the band |
|---|---|
| **The production method** | A method that makes more from the same energy and materials has a higher upper edge. A method that makes all that people want has no upper edge |
| **Pledges** | Backing raises debit limits (§4.6), so pledging lowers the highest ρ at which the consumption gate still rations. The lower edge does not move, because it must hold for a person to whom nobody pledged |
| **The essential list** | An essential service adds no debit to the person who receives it, and it still takes people's work. So a list lowers the lower edge and the upper edge |
### 5.4 Essentials are always affordable, by arithmetic first
> **1. The baseline credit's own arithmetic. A person's credit for staying alive is sized to cover what staying alive costs.** This is the ordinary case and it covers everybody, however little else they do. Nobody is assessed, nobody applies, and nobody decides they qualify.
> **2. A backstop for the abnormal case. A restriction arising from a person's standing reaches non-essentials only.**
> **The baseline credit is therefore not only a welfare provision. It is the error tolerance of the whole accounting.**
### 5.5 The disparity ceiling — what it bounds, and what it does not
> **Inside any one trust network's books, the ratio between the largest and the smallest lifetime pledge budget *per day lived* cannot exceed `24 ÷ F`.**
>
> **It bounds pledge budgets: the hours a person can commit over a lifetime, per day lived. It does not bound consumption.**
#### Why it is not a bound on consumption
> **The only limit on `P` is the population.** Committed backing across a network can never exceed the credit its subscribers earned, which bounds the sum. It does not bound one person's share of it, and nothing here does.
#### The comparison with money
> **What this result is for.** It says the gap in the demand lever in one network's books is small enough to state as a single number. The question that decides whether a network works is whether `F` sits inside §5.3's band, not what the exact ratio is.
#### It is an extreme, and nobody reaches it
##### An example, with the numbers
**A network with `F` = 10 h/day. Four whole lives, 80 years each.**
| | How the credit accrues | Lifetime credit | Against a life on baseline credit alone |
|---|---|---|---|
| **L — lives only** | 10 h/day, birth to death | 10 × 365 × 80 = **292,000 h** | **1.00×** |
| **M — the arithmetic maximum** | 24 h/day, birth to death | 24 × 365 × 80 = **700,800 h** | **2.400×** |
| **N — maximum, but childhood not credited** | 10 h/day to age 18, then 24 h/day | 65,700 + 543,120 = **608,820 h** | **2.085×** |
| **P — a very hard working life** | 12 h work/day, 300 days a year, ages 20 to 70 | 362,500 + 109,500 = **472,000 h** | **1.616×** |
**Person P's working years, shown in full:** 300 working days × (12 + 10) = 6,600 h, plus 65 rest days × 10 = 650 h, giving 7,250 h a year for 50 years. The 30 years outside that run at the baseline credit: 30 × 3,650 = 109,500 h.
> **The figure to quote is not 2.4×. It is that at `F` = 10 a very hard working life reaches about 1.6× a life spent only staying alive, and that `24 ÷ F` is the wall nobody gets to.**
**Write the bound as `24 ÷ F`, never as its value at one baseline credit.** 2.4× is what `24 ÷ F` returns at `F` = 10, and `F` is a value each network sets for itself (§5.1). A sentence that states 2.4× as the result has pinned a free setting, and the four lives in the table above are the `F` = 10 instance of a pattern that holds at every baseline credit.
#### The ceiling depends on two network choices, not one
> **A network that does not credit childhood has a stated ceiling of 2.4× that no subscriber can reach, and its most industrious subscriber falls short of it for a reason that has nothing to do with how hard they worked.**
#### Five conditions on the bound
### 5.6 Why hoarding does not beat the bound
### 5.7 What the simulations found
### 5.8 The real-distribution comparison
## 6. Consequences
### 6.1 Capitalism cannot function
> **Producers compete on quality, artfulness, and efficiency. They never compete on margin, because there is no margin to compete on.**
### 6.2 Exploitation and pollution self-penalize
### 6.3 Regulators invert into services
### 6.4 Taxation is unnecessary
##### An example, with the numbers
| | |
|---|--:|
| The worker is credited | **1,000 h** |
| Each consenting resident takes on | 1,000 ÷ 10,000 = **0.1 h** |
| A visitor who walks on the mown verge takes on | **0 h** |
**No credit moves from a resident to the city, so there is nothing to collect** (A3). The resident's portion is a record of debit, like any other.
**Three things are left to the network and the municipality.**
| | Whose decision |
|---|---|
| What counts as consent to a city's bundle of services | The municipality makes the rule, and each network decides whether it follows it (§2.7) |
| Which services are essential, and so add no debit to anybody | The network's published list (§4.2). A fire service is a likely entry |
| How many services a city runs, and how much of each | Government and local law (§2.9) |
**A person who benefits without consenting takes on nothing.** That is accepted, and it follows from §2.7.
### 6.5 Why the alternative-economy graveyard does not apply
| Failure | What happened | Aequitas |
|---|---|---|
| **Circulation** | Ithaca HOURS businesses were *"drowning in Hours"*; Burlington Bread piled up at cafés with no way to recirculate. Scrip flows to whoever buys inputs outside the network and stops. | 🟢 **Cannot occur. There is no medium of exchange.** Credit never moves (A3); only debit moves, attached to its object. Nobody can drown in credit they cannot spend because nobody ever receives credit *from* anyone. |
| **Valuation** | Warren (1830) could not reconcile labour-for-labour with skill and disagreeableness. Time banking, 45 years on, still reports chronic skill shortage from flat-hour crediting. | **Partly.** Training is credited work (A2, §4.5), which answers skill. A pledge can name whoever does unpleasant work (§4.6). It is not guaranteed that enough people pledge (OP-16, onerousness gap). |
| **Institutional** | Wörgl's scrip was suppressed by Austria's central bank *for working*, under the legal-tender monopoly. Ithaca died when its founder moved. | 🟢 **No issuer, no notes, nothing to counterfeit** — the legal instrument that killed Wörgl does not fit an accounting system. This is the substantive reason Aequitas must never be described as a currency. Founder dependency is answered only by the universality criterion (§2.1): a mechanism that depends on one person has a special case, and must pay its own maintainer from inside the system. |
### 6.6 There are no patents, and attribution is by recognition
## 7. Where the rest of the project lives
### Start here for any abbreviation or section reference
> **[`GLOSSARY.md`](GLOSSARY.md) is the index.** Every abbreviation this project uses — `OP-#` for an open problem, `A#` for an axiom, `IC-#` for an integrity check, `P#` for a named problem, `C#` for a critical-path item — resolves there, with a link to where it is defined. If a label in these documents means nothing to you, the glossary is the first place to look, not this document's search box.
### The companion documents
| What it is | Where |
|---|---|
| **The conformance requirements** — what must be true for an implementation to *be* Aequitas, written for implementers | [`Aequitas_Conformance.md`](Aequitas_Conformance.md) |
| **The objections register** — every open problem and every answered objection, with its status | [`Aequitas_Objections.md`](Aequitas_Objections.md) |
| **The plain-language companion**, assuming no economics background | [`Aequitas_Overview.md`](Aequitas_Overview.md) |
| **How adoption plausibly starts** — a reading of the historical record, not a statement of the system | [`Aequitas_Strategy.md`](Aequitas_Strategy.md) §5 |
| **The simulation programme** — what is being tested and in what order | [`Aequitas_Simulation_Roadmap.md`](Aequitas_Simulation_Roadmap.md) |
| **One paper per open problem** | [`open-problems/`](open-problems/) |
| **Settled working papers these documents still cite by name** | [`papers/`](papers/) |
### The rest of the project
| Folder | What is in it |
|---|---|
| [`../01-wiki/`](../01-wiki/) | One concept per page, linked to each other. **The worked detail behind most sections of this document lives here** — [`property-debit.md`](../01-wiki/property-debit.md), [`verification-ladder.md`](../01-wiki/verification-ladder.md), [`estimation-engine.md`](../01-wiki/estimation-engine.md), [`statistical-coverage.md`](../01-wiki/statistical-coverage.md), [`debit-taxonomy.md`](../01-wiki/debit-taxonomy.md) |
| [`../02-research/`](../02-research/) | Downloaded sources and original research notes, each with its citation and the date it was retrieved |
| [`../03-journal/`](../03-journal/) | A dated development log |
| `04-use-cases/` | End-user scenarios. **Held locally and not published, so there is no link to follow** |
| [`../05-marketing/`](../05-marketing/) | Public-facing material |
| [`../06-simulation/`](../06-simulation/) | Every simulation, one folder each, with its own README and results. **Where the numbers quoted in §3.9 and §5 were produced** |
| [`../07-outreach/`](../07-outreach/) | The outreach agent that puts these arguments in front of outside critics |
| `99-archive/` | Superseded versions and finished plans. **Held locally and not published, so there is no link to follow. Nothing in it is current** |
## Notes
