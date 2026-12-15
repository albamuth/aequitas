<!-- tag: fnd-aequitas-foundations-and-long-term -->
# Aequitas — Foundations & Long-Term Strategy

> **Version:** 1.3
> **Date:** 2026-12-08
> **Audience:** the people who implement Aequitas, and readers who want its exact rules.
> **What it is for:** it states the operating rules of Aequitas, so that a person can implement them. The simulations, the arguments and the history are in the other documents (§7).
> **Companion:** [`Aequitas_Conformance.md`](Aequitas_Conformance.md) — what must be true for an implementation to *be* Aequitas.
> **Companion:** [`Aequitas_Objections.md`](Aequitas_Objections.md) — the objections register.
> **Companion:** [`Aequitas_Overview.md`](Aequitas_Overview.md) — the plain-language version.

### How to read this document

**It is built to be read from the top down, and each section assumes the one before it.**

| Section | What it holds |
|---|---|
| **0** | What Aequitas is, and its three records: credit, debit and pledge |
| **1** | The eight axioms |
| **2** | The definitions: debit, credit, pledge, the ledger and the debit limit, a transaction, consent |
| **3** | The ledger rules: the event log, the kinds of debit, pollution, re-weighting, joint production |
| **4** | What a trust network does: eight jobs, in the order it does them |
| **5** | The settings that a network chooses: the baseline credit and the debit tolerance. And the disparity ceiling that follows from them |
| **6** | What follows if the system runs |
| **7** | Where the rest of the project is |

**Three labels mark what a rule does not settle.**

| Label | What it marks |
|---|---|
| **What it does not do.** | A thing that the rule does not do |
| **Left to each network.** | A job that a network must do, and must publish how it does it |
| **Not guaranteed.** | A result that the rules do not make sure of |

---

<!-- tag: fnd-toc -->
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

**Aequitas is a theory of cost. It is not a theory of value, and it does not need to be.**

Every previous attempt at objective accounting — Odum's emergy, Technocracy's energy certificates, the labour theory of value — claimed to have found what things are *worth*, and every one was refuted on the same ground: **supply-side only, ignores demand.**

Aequitas makes the narrower claim. **Cost is what a thing takes from the world; it is physical, and we can measure it. Value is what someone thinks it is worth; it is not physical, and we do not attempt to measure it.** Value enters the system as *pledges and feedback* (§2.4, §4.6), never as an accounting quantity.

**The system has three records. Each one is defined in §2.**

| Record | What it records | Where |
|---|---|---|
| **Credit** | Time that a person spent working | §2.3 |
| **Debit** | What a person took from the world, and from other people's work | §2.2 |
| **Pledge** | Hours of a person's own earned credit that they commit to something they want done. The hours that a person receives from pledges are that person's **backing** | §2.4 |

> **On the credit side, the substance is *time* — and time, not effort**. A credit records *time a human spent*, and the conceptual leap Aequitas asks of a reader is to see time itself as the finite thing being spent — like money is "spent" today, except that time is possessed by every person in exactly equal measure (24 hours a day) and can be neither hoarded, lent, nor transferred (A3 (non-fungibility)). Money accumulates without limit; time structurally cannot — you get 24 hours a day and no more, ever, and you cannot buy anyone else's. Effort, hazard, and skill are real differences between workers, but they resolve as *material* costs (A2 (time as measure)), never as a time-multiplier. So the spread of credit between two people is bounded by arithmetic, and what credit buys is the say over what gets made (§4.6, §5.5). *(That bound is conditional and is an absolute maximum rather than an expected spread; at `F` = 10 a very hard working life reaches about 1.6×, not 2.4×. See §5.5.)*

> **Credit is not wealth, and this document bounds no one's wealth.** Wealth is an accrual of material gains and property, and in these books property is debit (§3.2, §4.5). How much property a person can hold is set by the consumption gate `D ≤ ρ·(C + P)` (§2.5), and `P`, the backing other people have pledged to them, has no per-account limit (§5.5). So a person with many pledges behind them can hold more than a person with none, by any amount the pledgers' budgets allow. What makes that different from money is that backing is a one-time grant that cannot be lent, rented, charged for, or used to hire anybody (§5.5), and every hour of it was earned by a verified person who spent it once (§4.6).

Everything downstream — no capitalism, no rent, no taxation, no externalities, no inflation — is a *consequence* of taking the cost rule seriously and applying it without exception.

---

<!-- tag: fnd-s1 -->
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

The axioms say what cost is and whose it is. This section defines the terms that the rules of §3 to §6 use.

<!-- tag: fnd-s2-1 -->
### 2.1 The three criteria, and why they are the test

A criterion is a standard that a claim must meet before a person accepts it.

Axioms cannot be tested. They are chosen, and the rules follow from them by argument. What can be tested is a mechanism that is built on them. **Each mechanism in this document was tested against three criteria before it was accepted.**[^criteria-source]

- **Universality.** One mechanism covers every case. No profession, nation or class has an exception. A system with exceptions cannot be shown to be wrong, because each awkward case gets a new exception. A mechanism that depends on one named person has an exception too. Ithaca HOURS, a local currency, ended when its founder, Paul Glover, moved away. So each mechanism pays its own maintainer from inside the system: the people who audit a network's records are credited for that work, and the subscribers who asked for it take on its hours.
- **Decentralization.** A stranger can check a claim, and needs nobody's permission to do it. Where a person must be trusted, that person becomes the thing to capture.
- **Fecundity.** The system pays for its own upkeep and rewards its own improvement. A system that an enthusiast runs for no credit stops when the enthusiast leaves.

**To apply the three, name the exploit first.** Say who gains if the mechanism is gamed, and read the mechanism as that person would.

---

<!-- tag: fnd-s2-2 -->
### 2.2 Debit

> **A debit is a record that matter or energy was taken from the world, together with a statement of who holds the consequence.**

A debit is a count. It is not a bill: nobody collects it, and no account is ever settled.

All matter and energy is in scope, down to the oxygen that a person breathes in and the carbon dioxide that they breathe out.

#### Whose debit it is

**A flow is attributed to the person who caused it** (A1). Courts use the same principle: responsibility belongs to the person who was in fact responsible. This is [David Ellerman's labour theory of property](http://et.worldeconomicsassociation.org/files/WEA-ET-5-1-Ellerman.pdf). It says who did what. It does not say what a thing is worth, so it has none of the problems of a labour theory of value.

> **Only people act. A tool does not act, a machine does not, and neither does the owner of one.** So responsibility attaches to people, and never to machinery or to its owner.

#### What a debit is stored as

**A debit is stored as separate physical quantities, and not as one number:** kilograms of a substance, joules, hours of work, cubic metres of water, years of occupied land. A network calculates one number from them only when a person needs to compare two things. It makes that calculation at that moment, with the current figures for what a unit of each quantity takes to make or to clean up.

#### Every record is one link in a chain

**A debit is recorded for a parcel.** A parcel is one delivery, or one holding, of one substance. Its record says what the substance is, how much there is, where and when the parcel changed hands, and who held it before. **So the record of a parcel leads back to the records of the parcels and the work that made it.**

##### An example, with the numbers

A bakery bakes a loaf, and sells it on the same day. Four records stand behind the loaf. *(Illustrative digits.)*

| Record | Amount for this loaf | Where the record came from |
|---|--:|---|
| Flour, water and salt | 0.8 kg | Sack F-1107. The mill handed it to the bakery at the bakery's door on Monday. The sack's record leads back to the mill, and from the mill to the farm |
| Gas | 0.15 m³ | Parcel G-2214. The gas company handed it to the bakery through the bakery's meter, on the day of baking. That is a hand-off, as the sack is. The parcel's record leads back to the people who extracted the gas and piped it |
| The baker's work | 0.2 h | The bakery's shift log for that day |
| Carbon dioxide from the oven | 0.3 kg | The gas that the oven burned: 0.15 m³ × 2.0 kg of CO₂ for each cubic metre |

The first three records are what the loaf used up, so they are the loaf's cost. The fourth is pollution. The bakery caused it when it burned the gas.

#### Two kinds of debit

**Property debit** is the record of a thing that a person holds: its material, the work that made it, and any pollution that belongs to the thing itself. When the thing is handed on, the material and that pollution go to the new holder. The hours that made the thing are shared among its holders by how long each one held it, and each holder's share stays with that holder.

**Consumption and pollution debit** is the record of what a person used up, burned or released. It never moves. It stays on the record of the person who caused it.

**One axiom decides each kind.** A1 decides a consumption or pollution debit: it follows the person who caused the flow. The people of a mine keep the pollution of the mine's fuel, and a driver keeps the exhaust of their own car. A5 decides a property debit: it follows the thing. The gold in a ring is on the record of the person who holds the ring. When the ring is handed on, the record of the gold goes to the new holder.

Two kinds of pollution are property debit, because they belong to a thing: the pollution that a thing will give off when it is used, such as the exhaust of a litre of petrol, and the pollution that the thing's own material gave off in becoming that thing, such as the carbon dioxide of the limestone in cement.

##### The loaf, after the sale

| Record | Kind | Whose it is after the sale |
|---|---|---|
| Flour, water and salt, 0.8 kg | Property | The buyer's. It went with the loaf |
| Gas, 0.15 m³, and the work behind it | Property | The buyer's. It is in the loaf's record, as part of what the loaf used up |
| The baker's work, 0.2 h | Property | Shared by holding time. The bakery held the loaf for some hours, and the buyer holds it from the sale |
| Carbon dioxide, 0.3 kg | Pollution | The bakery's people, permanently. The buyer did not light the oven |

No number was added to these figures, and no total was stored. When the buyer eats the loaf, the loaf is used up, and its record stays on the buyer's record permanently.

#### A thing's cost is all the work it used up

> **All the work a thing used up on its way is tallied and counted as its cost.** The tally runs back through every step in the chain of records.

A farmer grew and harvested the wheat. Mill workers ground it and packed the flour. Drivers and a warehouse moved and stored the sack. The gas company's people extracted the gas and piped it. Each hour of that work was recorded when it was done. A network reads each step's hours against what that step put out.

| Step in the chain | This loaf's share of the work |
|---|--:|
| The farm grew and harvested the wheat | 3 minutes |
| The mill ground the wheat and packed the flour | 1 minute |
| Drivers and a warehouse moved and stored the sack | 2 minutes |
| The gas company extracted and piped 0.15 m³ of gas | 0.6 minutes |
| **The material and the gas, counted in work** | **6.6 minutes** |
| The baker's work on the loaf | 12 minutes |
| **The loaf's cost, counted in work** | **18.6 minutes, which is 0.31 h** |

*(Illustrative digits. The work behind the water and the salt is counted in the same way, and it is left out here.)*

**In plain words: a weight becomes hours when a network tallies the work of every step that the weight passed through.** This is what A5 means by *what was materially consumed to make it*.

**The tally holds only what the loaf used up. Three things are not in it.**

- **Tools and buildings that were still there afterwards:** the tractor, the mill, the delivery van, the gas pipe and the oven. Their hours are on the records of the people who hold them.
- **The pollution from what each step used up,** such as the tractor's fuel and the oven's gas. It is on the record of the person who used the fuel up.
- **The training of the farmer, the mill workers and the baker.** It was recorded where it happened, at that time.

#### What a debit counts

> **A debit counts only what a person takes from the world or from other people.**

A person can take three things.

- **Matter and energy:** 0.8 kg of flour, water and salt, or 40 litres of petrol.
- **Another person's hours, which the person asked for:** a barber's 0.5 h.
- **A thing, with the record of all the work that made it:** a loaf that has 0.31 h in its record.

**A person's own hours are in their debit only when the hours are in a thing.** A thing's cost is the same whoever made it (A5), and the thing can pass to another holder. So 2 hours that a person spends on a repair of their own roof go into the roof's record, and the roof's record is on the record of its holder.

**Hours that are in no thing, and that no other person worked, are not a debit.** The hours that a person spends keeping themself alive are the case. They are the person's own time, and they make no thing that another person could hold. The food that the person eats and the air that they breathe are taken from the world, so those are debit.

##### An example, with the numbers

One person, one day. Their network credits 10 hours a day for staying alive. *(Illustrative digits.)*

| What the person did | Credit | Debit | Why |
|---|--:|--:|---|
| Ate food that has 0.4 h in its record | — | **0.4 h** | Taken from the world, and from the people who made it |
| Had a haircut that they asked for, 0.5 h | — | **0.5 h** | Another person's hours |
| Repaired their own roof, 2 h | 2 h | **2 h** | The hours are in the roof's record |
| Cooked their own dinner, 1 h | inside the 10 h | **0 h** | It is part of staying alive |
| Read a novel for pleasure, 2 h | 0 h | **0 h** | Rest and pleasure are not work |
| Stayed alive | 10 h | **0 h** | Their own time, in no thing |

#### A debit is a dated reading

**A debit can change.** When a better measurement is made, the network calculates again every record that used the old figure (A6).

#### What A4 requires

**A4 (no externalities) asks two things of every consequence.**

- **Coverage.** The consequence stays inside the accounting. It is calculated and recorded, with no exception.
- **Attribution.** It is assigned to the person who caused it, and to nobody else. Where that person is not known, the consequence is recorded and held unassigned.

A4 does not ask that a cost is in the thing that was made. The carbon dioxide from the bakery's oven is covered and attributed: it is on the record of the bakery's people, and it is not in the loaf.

#### A pollutant is counted as the work of cleaning it up

> **The debit of a pollutant is counted as the work of putting the world back: the work of removing the substance, and the work of repairing what it damaged while it was there.**

Two other measures are possible, and neither can be used. The first is what the harm was worth to the person who suffered it. That is a value, and no instrument measures a value: two people with the same harm report different figures. The second is what a person would pay to avoid the harm. That is a price, and A5 leaves no price in the system. The work of removal is hours, materials and energy in a process. Any person with the same equipment measures the same figure.

##### An example, with the numbers

A person releases 1 tonne of CO₂. *(Illustrative digits.)*

- **Ask what the harm was worth.** Each person who is asked gives a different answer. Nobody can calculate it again.
- **Read a price for carbon from a market.** On one day the price is about €70 on the [EU Emissions Trading System](https://en.wikipedia.org/wiki/European_Union_Emissions_Trading_System), and a few dollars for some voluntary credits. The next day it is different.
- **Measure what removal takes.** At 0.05 h for each kilogram, it is 50 hours. Any person with the same equipment can measure it again.

**The ledger stores 1 tonne, and not 50 hours.** The network calculates the hours when a person asks. When capture takes half the work, the same stored tonne comes to 25 hours, in every record that has one.

**What it does not do.** The figure is the work of a clean-up. It does not say how bad a harm was. The work of repair is harder to measure than the work of removal.

<!-- tag: fnd-s2-3 -->
### 2.3 Credit

> **A credit is a record that a person spent an hour of their life on work. It is a true statement about the past, so it belongs to one person and never moves.**

**A credit belongs to one person and never moves, and that follows from A1 rather than being a design choice.** A credit records who was responsible. Responsibility is a fact about a person. Facts about people do not change hands, so there is nothing coherent to transfer (A3).

#### Everyone earns at the same rate

**There is no multiplier for a profession, a rank, a skill, or a hazard** (A2). Real differences between workers are real, and every one of them lands as a material cost instead.

| The difference | Where it lands |
|---|---|
| **Hard work** | The extra food a labourer eats is recorded as **real food-production cost** |
| **Dangerous work** | A harm discovered later is injected back as debit into the products and services made by the process that caused it (§3.6) |
| **Skilled work** | **Training is credited work in its own right, and its cost is settled at the time of training.** Nothing is charged to whoever uses the skill later (§4.5) |

**None of the three is a larger number for the same hour.**

#### What counts as work

**A1 says what work is: something a human being does for a human being, who may be another person, many people, or the worker.** The three rows below are that sentence, set out as a test.

> **A trust network may credit an activity only if that activity is at least one of these three things.**

| | What it means | An example |
|---|---|---|
| **Production** | Matter or energy is turned into something | Milling wheat into flour |
| **A service** | Something is done for a person, an organisation, or oneself, often with nothing to hand over | Setting a broken arm |
| **Enrichment** | A person gains knowledge, skill or culture, or passes it on | Teaching a child to read. Learning to read |

**What "for a human being" means.**

| It does not mean | Because |
|---|---|
| **A test of how much anybody valued the work** | Verification asks whether the work happened and whether a receiver accepted it. It never asks how much anyone valued it (§4.2). What people want is recorded by pledges and signals (§4.6) |
| **That the worker is left out** | A1 names the worker: *or for themself*. Whether a network counts the work of staying alive, and for how many hours, is still that network's choice (below) |
| **That rest and pleasure for oneself are work** | A1 says they are not. They are not needed to keep the person alive, and they benefit nobody else (below) |
| **That work can be for an animal or a thing** | Work on an animal or a thing is done for the person it belongs to. A pet groomer works for the dog's owner, and not for the dog |

**This is a threshold, not a filing system.** An activity qualifies if it is at least one of the three. Which one it is, is never recorded, and it never changes the figure.

**An hour that is all three is still one hour.** An apprentice plumber's single hour turns copper into working plumbing, fixes a customer's pipes, and teaches them a trade. That is production, a service, and enrichment, in the same hour. It credits as one hour. Splitting it would need a convention nobody can measure (§2.8), and there is no reason to want one.

> **The three categories decide whether an hour is creditable. They never decide how much it credits.** No rule in this system may credit production at one rate and enrichment at another, or divide a single hour between them (§4.5).

#### The three-category test is the boundary. What sits inside it is the network's choice

**Which activities a network *always* credits — childcare, schooling and whose schooling, subsistence farming, untrained medical assistance — is not settled by this document and should not be.** It is exactly the kind of question A8 leaves to networks competing in public.

> **The three categories are the outer wall, and they do not vary. The list of always-credited activities sits inside that wall, and it does.**

**Not guaranteed.** That a network does not stretch its list. A network cannot declare loyalty to itself creditable, because loyalty is not production, not a service, and not enrichment. It can still stretch *enrichment* a long way (OP-10, weighting governance). The checks are that a network publishes its evidence rules before anyone joins (§4.2), and that another network calculates a claim again through its own rules.

#### Why enrichment is named separately

**To give grounds for crediting work no economy has ever credited.** Going to school is work, and today the student or their parents pay for it, which is the relationship inverted. Teaching your own child is work. Caring for a relative is work. None of it is paid today, and all of it passes the threshold.

**Enrichment can seem to benefit one person only. Its benefit is to society as a whole** (A1).

| The person | What the person gains | What society gains |
|---|---|---|
| An apprentice who trains as a plumber | A trade | A plumber who gives services that people need |
| A student of English literature | Knowledge of a subject | A scholar who contributes to society |
| A child in the fifth year of school | Reading, writing and arithmetic | A person who is becoming able to contribute to society |

**So a student's hours are work, and a network may credit them** (§4.5).

##### An example, with the numbers

**A network with `F` = 10 h/day credits a school day as 5 hours.** *(Illustrative digits.)* A child in the fifth year of school is credited 10 + 5 = 15 hours for that day. The 5 hours are the child's own time, and they are in no thing, so they add 0 hours of debit (§2.2).

**Rest and pleasure are different.** What a person does only for their own rest or pleasure benefits nobody else, and A1 says it is not work (below).

##### A network ratifies the kinds of enrichment that it credits

**Terms used here.** A network **ratifies** a kind of work when it publishes an evidence rule for that kind (§4.2). Hours that meet the rule are then credited.

**A service has a receiver, and the receiver's confirmation shows that the work was done and that somebody asked for it** (§4.2). Much enrichment has no such receiver. The people who will benefit from a student's study are not yet there to confirm anything.

> **So a network ratifies the kinds of enrichment that it credits, with one published evidence rule for each kind. Aequitas does not say which kinds a network ratifies, and it does not say how a network decides.**

**How a network governs itself is outside this document** (§2.9, §4.2, A8). The three rows below are examples of what a network could decide. None is a rule of Aequitas.

| What a network could decide | What follows |
|---|---|
| **Study, under a rule that rests on accreditation** | A student's hours are credited when an accreditor on the network's published list recognises the school. 1,000 hours at a recognised school are 1,000 h of credit. 1,000 hours at a school that no accreditor recognises are 0 h |
| **Schooling on the essential list** (§4.2) | The child is credited for the hours of study and the teacher for the hours of teaching, and those hours add no debit to anybody. A class of 25 children and a school day of 5 hours add 25 × 5 + 5 = 130 h of credit and 0 h of debit |
| **Research** | A research fund works by pledges (§4.6). The network holds the pledged hours and releases them under criteria that it published. The researchers receive backing and no credit. A network can instead put a kind of research on its essential list, and then it credits the work |

*(Illustrative digits.)*

**What it does not do.** Each row is a way to make credit with no debit beside it, and the one check is the evidence rule that the network writes. An accreditor can be captured. The people who control a network decide what its essential list holds and what its fund releases.[^network-examples]

#### Keeping yourself alive is work a network may recognise

**One rule covers this, and it is the same rule that covers every other activity.**

> **A network publishes what it recognises as work. Time spent on recognised work is credited, at one hour for one hour** (§4.2).

**Self-continuance — sleeping, eating, washing, and other bodily upkeep — is an activity a network may recognise.** Where a network recognises it, those hours credit like any other recognised hours. Where it does not, they do not. Which activities a network recognises, and how many hours it counts for each, is that network's own choice (§5.1, A8).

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

A network credits a night nurse for 8 hours beside a patient. In those hours she feeds him, washes him and watches over him. The patient gets well and goes home, and he now does the same things for himself. They are done for the same human being, and they take time. **The network credits him for that time, as it credited her.**

**What is credited is the time, and never the act.** A credit does not measure value, so it cannot be based on effort. Effort differs from one person to the next, and no instrument reads it. Time is the one measure that every person lives through in the same way. So a network does not reward sleep. It credits the time that staying alive takes.

**These hours add no debit.** A debit counts only what a person takes from the world or from other people (§2.2). The food a person eats is debit. The hour they spend eating it is their own time.

**The number of hours is an estimate that the network publishes.** A network does not check how long anybody slept. It decides how many hours a day self-care takes, publishes that number, and credits it to every living member (§2.8, §5.1). A7 already has a network estimate what it cannot measure, by a published method. One purpose of the number is to keep the spread between people small (§5.5).

**The evidence is proof of life.** A verified living human has demonstrably maintained itself. It is the strongest evidence in this system and costs almost nothing to check (§4.2). Any contact with the network is proof: a shift log, a purchase, a pledge. So the baseline credit is given at a contact, for every day since the last one, and never at a set time of day.

###### An example, with the numbers

**A network with `F` = 10 h/day.** A member makes no contact with it for 7 days. At the next contact the network credits 7 × 10 = 70 hours.

##### The baseline credit is one figure for all of self-care

> **The baseline credit is one figure for everything a person does to keep themself alive. A network does not record how a person spent those hours.**

**Sleep, eating, washing and cooking for oneself are all inside it.** A record of each act would need a log of every person's sleep, meals and washing. A network keeps no such log. It publishes one figure, and proof of life is the evidence (§4.2).

**So an act that the baseline credit covers is not claimed a second time.** A network's list for the baseline credit says which acts it covers (§5.1). A person who cooks their own dinner has done work that the baseline credit already counts.

###### An example, with the numbers

**A network with `F` = 10 h/day, of which 1 hour is for eating and preparing food** (§5.1). On one day a person spends 1.5 hours on cooking and eating. On the next day they spend 0.5 hours.

| | Credit for self-care |
|---|--:|
| The day with 1.5 hours of cooking and eating | **10 h** |
| The day with 0.5 hours | **10 h** |
| A claim of 1.5 hours of cooking for oneself as separate work | **0 h** more |

##### Rest and pleasure for oneself are not work

> **What a person does only for their own rest or pleasure is not work (A1). A network credits none of those hours.**

**The reason has two parts: the hours are not needed to keep the person alive, and they benefit nobody else.** A person who reads a novel or plays a game for themself does something that they chose, and their life does not depend on it. The hours add no debit either, because they take nothing from the world or from other people (§2.2). The novel is a thing, and its debit came with it.

**A person's own hours on themself, in three rows.**

| The hours | Credit | Debit for those hours |
|---|---|---|
| **Needed to stay alive:** sleep, eating, washing, cooking for oneself | The baseline credit, as one figure | None (§2.2) |
| **Work on a thing that the person holds:** a repair of their own roof | The hours worked | The same hours, in the thing's record (§3.2) |
| **Rest and pleasure:** a novel, a game | None | None |

**Study is not rest or pleasure.** It is enrichment, and its benefit is to society as a whole (above). A student's hours are credited under the network's rule for training (§4.5).

**The same line holds when another person does the work.** A paramedic who keeps a person alive is credited, and the person takes on no debit for those hours. A surgeon who does cosmetic surgery that a customer chose is credited too, and the hours are the customer's debit (§4.5).

##### What the three-category test does not license

**To pass the test is not the same as to be credited.** A network credits no kind of work for which it has published no rule (§4.2). No account may claim more than 24 hours of activity in 24 hours (IC-7). In a network with `F` = 10, a person who sleeps 8 hours, eats for 1, washes for 1 and works 8 records 10 + 8 = 18 hours.

<!-- tag: fnd-s2-3a -->
### 2.4 Pledge

> **A pledge is a grant of backing. A person commits hours of their own earned credit to something they want done. The person or people that the pledge names receive those hours as backing.**

**Terms used here.** A person's **pledge budget** is the number of hours that they may still pledge: all the credit they have earned in their life, less the hours they have pledged already. A person's **backing** is the hours that pledges have awarded to them. It is the `P` of §2.5.

**A pledge is the record of demand.** A debit says what a thing took. A credit says who worked. A pledge says what a person wants done (§0). What a network does with pledges is §4.6.

#### What a pledge is drawn from

**A pledge is drawn from credit that the pledger earned, one hour for one hour** (A3).

| | What happens on the day of the pledge |
|---|---|
| The pledger's credit | It does not move, and it does not fall (A3) |
| The pledger's pledge budget | It falls by the hours pledged. No path returns them |
| The pledger's debit | It rises by 0 h |

**Backing that a person receives adds nothing to their pledge budget.** A pledge budget is credit that the person earned, and nothing else.

**A pledger does not say which credit a pledge uses.** The pledge is drawn from every credit record that the pledger has not yet pledged in full, in proportion to the hours of each record that are left. A pledge of 1 h, made when 5 h of one record and 2 h of another are left, is 5/7 h from the first record and 2/7 h from the second. No physical trace says which credit a pledge used, so this is a declared convention (§2.8).

#### What a pledge names

**A pledge names a person, or it names the conditions under which one person or more will be named** (A3). A pledge to a fund, a cause, an organisation or a prize is a pledge under conditions. It backs nobody until its conditions name a person.
#### A pledge is not a transaction

> **A pledge is not a record of goods, of a service, or of enrichment, and it moves no debit** (A3).

**The pledger takes on no debit by a pledge, and receives no thing by it.** Where pledged work makes a thing, a person who takes that thing takes on its debit in a separate hand-off (§2.6).

**A person who receives a pledge may give a reward for it.** The reward is a gift, and its debit stays with the giver (§2.6, rule 3). A reward can also be a benefit that is not a thing, such as the first right to buy.

##### An example, with the numbers

A maker gives a chair that reads 20 h to a person who pledged 20 h to the maker. No hand-off is recorded. *(Illustrative digits.)*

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

**Backing is counted beside the person's own credit when their debit is checked** (§2.5). That is all it does.

| Backing cannot be | Because |
|---|---|
| **Taken back** by the pledger | The pledger's budget was spent on the day of the pledge |
| **Reassigned** to another person, in life or at death | It is a record of one grant to one person |
| **Traded or lent** | It never moves, as a credit never moves |
| **Exchanged in a purchase** | A purchase adds to the buyer's debit. It takes nothing from their backing, and the seller receives none of it (§2.6) |
| **Pledged onward** | A pledge budget is credit that the person earned, and nothing else |

##### An example, with the numbers

A person has 146,000 h of credit. 300 people pledged 100 h each to her, so her backing is 30,000 h. *(She is person C of §2.5.)*

| What happens | The result |
|---|---|
| She takes a thing that reads 500 h | Her debit rises by 500 h. Her backing stays 30,000 h. The seller's backing rises by 0 h |
| She tries to pass 10,000 h of her backing to her daughter | Not available. Her backing stays 30,000 h. Her daughter's rises by 0 h |
| She pledges to other people | Her pledge budget is 146,000 h, the credit she earned, less what she has pledged already. Her backing adds 0 h to it |
| One of the 300 pledgers wants 100 h back | Not available. The pledger's budget stays spent |
| She pledges 50 h to a fund for a clean river | Her pledge budget falls by 50 h on that day. Nobody's backing rises yet. When the fund's conditions name two workers, their backing rises by 50 h between them |

<!-- tag: fnd-s3-0 -->
### 2.5 The ledger, the consumption gate and the debit limit

**§2.2 to §2.4 define a debit, a credit and a pledge one at a time. A ledger is what you get when you hold all of one person's together.**

> **A person's ledger is three numbers, side by side.**
> **`C`, their credit — every hour of their life the books have recorded as work.**
> **`D`, their debit — every hour their consumption is currently reckoned to cost, once the bundle of physical quantities is converted at today's weightings.**
> **`P`, their backing — every hour that pledges have awarded to them (§2.4).**

**None of the three is a currency, so they never cancel each other.** Nothing is netted, nothing is spent, and no fourth number is produced by subtracting one from another. A ledger is a way of looking at one person's consumption beside their work done and the backing that pledges have awarded to them.

**Two things follow, and §3 depends on both.**

**1. All three numbers only ever rise.** A purchase adds to `D` and takes nothing from `C`, because credit is not something you hand over (A3). A pledge adds to the recipient's `P` and is never taken back (A3, §2.4). There is no stored lump to draw down and nothing to run out of.

**2. So credit balances debit as a ratio, and nobody holds a balance.** *Balances* is a verb here: credit stands against debit, up to a multiple the network sets. *A balance*, a stored number that could be drawn down, does not exist (A6). A trust network's consumption gate is:

> **`D ≤ ρ·(C + P)`**

where **ρ** (said "rho") is a multiplier the network sets, called its **debit tolerance** (§5.3). The right-hand side, `ρ·(C + P)`, is the person's **debit limit**: the most debit they may have. At ρ = 1.2, a person may take on debit up to 1.2 times their recorded credit plus the backing pledged to them. A person with 146,000 h of credit and 30,000 h of backing has a debit limit of 1.2 × 176,000 = 211,200 h.

**ρ multiplies both terms.** A2 says one hour credits as one hour, whoever worked it. Write the consumption gate `ρ·C + P` instead and a pledged hour balances less debit than a worked one, which is a rate distinction between two hours. It also puts backing beyond ρ's reach, leaving a network no instrument to ration with (§4.6, §5.3).

**`P` counts committed backing only.** A pledge may be made to a fund, a cause, a company or a municipality, and it backs nobody until it is distributed to a named person (§4.6).

**None of the three is stored anywhere.** All are recomputed from the event log whenever anyone asks (A6, §3.1), so a better weighting model changes `D` for everybody, backwards through history (§3.6).

##### An example, with the numbers

Three people, all aged 40, in a network with a baseline credit of 10 hours a day and ρ = 1.2. **A median lifestyle commands about 1,380 hours of other people's labour a year** (§3.9). The debit column counts 1,380 hours for every one of the 40 years. That is the upper case. What a person was given as a child stays with whoever gave it (§2.6, rule 3), so a real ledger reads lower (§4.4).

| | Credit `C` | Backing `P` | Debit `D` | May still take on, `ρ·(C + P) − D` |
|---|---|---|---|---|
| **A — stays alive, and works 1,000 h a year** | 40 × (3,650 + 1,000) = **186,000 h** | 0 | 40 × 1,380 = **55,200 h** | **168,000 h** |
| **B — stays alive, works nothing, consumes the same** | 40 × 3,650 = **146,000 h** | 0 | **55,200 h** | **120,000 h** |
| **C — like B, and 300 people have pledged 100 h each to them** | **146,000 h** | **30,000 h** | **55,200 h** | **156,000 h** |

**Nobody's numbers ever went down.** A's extra work did not cancel A's consumption. It widened the gap between figures that only grow. C's credit did not move either — three hundred people spent their own lifetime pledge budgets, permanently, and got nothing back (§4.6).

<!-- tag: fnd-s2-4 -->
### 2.6 Transactions and sales

> **A transaction is a hand-off. One person gives another a physical thing, and the debit riding with that thing goes too. That is a sale, and there is no other kind.**

**Nothing is added to the figure, and no price is set** (A5). The buyer does not pay the seller, because there is nothing to pay with: credit never moves (A3). What the seller gets is that the thing, and its debit, are no longer theirs.

**Three rules govern every hand-off.**

**1. Taking the thing means taking what rides with it.** You cannot accept an object and disclaim its debit.

**2. Nobody can be made to receive anything.** *Custody follows possession* means there is no right to accept an object and then refuse its debit. It does not mean anyone can be forced to take an object in the first place. Read the second way, the rule would license dumping rubbish on strangers, which is the abuse it exists to stop (§3.10). The same holds for work. Work done on a thing a person holds adds to that person's debit only if they accepted the work (§2.7, §3.2).

**3. Handing a thing to somebody outside the system is not an event.** No record is made, so the books still show you holding it and you keep the whole weight. A ledger only ever lightens when a real new holder takes the thing on. A gift inside the system that is not recorded as a hand-off is the same case. The receiver accepted nothing on the record, so the debit stays with the giver (§2.7).

##### An example, with the numbers

A shop holds a bicycle. Its record holds **18 kg** of steel and aluminium, 40 hours of making, and 3 hours of fuel the shop burned collecting it from the factory.

| | The shop, before | The buyer, after |
|---|---|---|
| The metal | 18 kg | **18 kg.** It moved with the bicycle |
| The making-hours | 40 h, the shop's holding-time share so far | starts at **0 h**, and grows the longer they keep it |
| The shop's collection fuel | 3 h | **0 h.** The shop burned it, so the shop keeps it |

**So a second-hand bicycle starts cheap for a new owner and grows heavier the longer they hold it.** No margin was taken, no money is visible to the books at all (§4.8), and the only thing that moved was an object and its debit.

<!-- tag: fnd-s2-4a -->
### 2.7 Consent

> **A debit lands on a person by their own act, or by their acceptance. It never lands by another person's act alone.**

**Terms used here.** A person's **own act** is something they did themselves: they burned the fuel, they ate the loaf. **Acceptance** is a recorded agreement to take something on: a hand-off the receiver agreed to (§2.6), a service the receiver asked for and confirmed (§4.2), or a membership that lets somebody else buy for them (§3.5).

**This is the second of the two grounds stated at the head of §1.** The first is responsibility: a person answers for their own acts (§2.2). Courts already use both. An obligation needs agreement, which is contract. A harm done to a person without their agreement belongs to whoever did it, which is tort.

**Why consent.** Where a person has not consented, their autonomy comes first. A pollutant is the plain case. It affects other people who did not agree to it, so it cannot land on them, and it stays with whoever released it (A4, §3.4).

#### The rules this is the reason for

**Consent is the reason behind seven rules of this document.**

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

*(Illustrative digits.)*

**In plain words: ask what the person did, or what they agreed to. If the answer is neither, the debit is not theirs.**

#### The limits of consent

| It does not mean | Because |
|---|---|
| **Consent to the figure** | A person consents to an act: a purchase, a service. The weight of that debit is a dated reading, and §3.6 re-weighs it when the science improves. Nobody is asked again |
| **A right to stay unrecorded** | Consent governs debit. It does not govern recording. A7 puts every human in the books whether they take part or not (§4.1) |
| **A measure of harm** | Autonomy is the reason a pollutant stays with whoever released it. It does not set the size. The size is the work of cleaning it up (§2.2) |
| **Consent read from a status** | A network may publish a rule that reads consent from a status, such as living in a town for a year. **That is the network's published rule. It is not consent in the sense of this section** |

#### What Aequitas leaves to each network

**Aequitas says only that consent must be given. What counts as consent, and what evidence shows it, is each network's published rule** (§2.9, §4.2). Who can consent, and to what, is the network's decision too (§4.6). A purchase made for other people needs evidence that they authorised it beforehand, and a child may be the buyer or the person bought for.

**The reason is that these are legal questions, and Aequitas is not a legal system** (§2.9).

<!-- tag: fnd-s2-5 -->
### 2.8 Measurement and convention

**Some numbers this system needs are facts about the world. Others are choices. The two must never be confused, and the way to tell them apart is one question.**

> **Did the thing being divided leave a physical trace?**
>
> **Where it did — measure it.** Feed energy, the heat needed to crack crude oil, and a turbine's trade-off between heat and power are facts about a process.
>
> **Where it did not — declare a convention and say so.** A convention is a choice the system makes and names. Holding time, hours worked and the baseline credit's published durations are used this way.
>
> **Or refuse to divide.** Where nothing was divided in the world, the system need not divide it in the books either. Nothing is chosen, so this is not a convention.

**A convention that is declared is not an ad-hoc rule. A convention disguised as a measurement is.** Every choice the system makes is named here.

> **A figure computed at a network setting is printed beside that setting.** The settings are the ones §2.9 lists, such as the baseline credit `F` and the debit tolerance ρ. At `F` = 10 and ρ = 1.2 the baseline credit alone balances 4,380 h of debit a year, against a median lifestyle of 1,380 h. At `F` = 2 it balances 876 h. So "the consumption gate never binds" is true at the first setting and false at the second, and a sentence that drops the setting reads as a fact about every network.

**The third move is the strongest of the three and should be tried first.** §3.8 is the case: a joint process's energy was not spent partly on one output and partly on another, it was spent entirely on both, so there is no fraction to find and no convention needed to stand in for one. A convention is what you declare when a division is genuinely required. It is not what you declare to avoid noticing that one is not.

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

**Splitting shared overhead across outputs has nothing to split.** Under §4.5 all capital and overhead accrues to the asset, never to the outputs. The barn stays with the farm's operators; the hide and the beef have only what they themselves consumed. See [`OP-17_coproduct_allocation.md`](open-problems/OP-17_coproduct_allocation.md) and [`OP-23_capital_and_pollution.md`](open-problems/OP-23_capital_and_pollution.md).

> **The project's hard problem is division, and specifically division of what left no trace.** See the objections register, §0.

<!-- tag: fnd-s2-6 -->
### 2.9 What this document answers, and what it does not

**Aequitas is a system in the sense that capitalism is a system.** It is not an organisation, a protocol, a piece of software, or a body that anyone joins. It is a set of principles about how cost is accounted for.

> **Cost accounting is the principle. Records and data collection are praxis, carried out by implementers.**

**It asks society to change one thing.** Municipal government, planning bodies, courts and the civil service are kept. Only their economic nature changes — they stop being funded by extraction and are credited for the work they do. The target is oligarchic capture, not administration that works.

Trust networks operate in the real world and must deal with governments, courts, statutes and regulators. **That is their problem, not this document's.** How an implementer stays lawful where it operates is up to that implementer. Capitalism has no chapter on data protection. Banks do.

#### The test for what belongs here

> **If a principle survives at both ends of a dial, the dial is not part of the principle.**

**Two thought experiments, both fully compatible with everything in this document.**

- **A machine-governed society with no transparency at all**, where only the machines read the ledgers and no human ever does.
- **A society with total transparency and no privacy at all**, every record public to everyone.

**The accounting is identical in both.** Conservation still holds, the integrity checks still recompute, the leftover rule still runs, the disparity ceiling still binds. Nothing in this document changes.

**So how much people can see is not a foundational question.** It is a dial, and §4.7 is right to leave it to the network. The same reasoning applies to storage technology, jurisdiction, corporate form, and how an implementer handles the law.

#### Which settings vary from one network to the next

**A8 says everything below the axioms may differ between networks, provided the network publishes what it runs. These are the settings that do differ.**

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

**A network must publish what it runs, and anyone else must be able to re-compute its claims** (§4.2, §4.7). Publishing is the condition on the variance, not an extra courtesy.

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

---

<!-- tag: fnd-s3 -->
## 3. The ledger rules

<!-- tag: fnd-s3-1 -->
### 3.1 Structure — an event log, not a balance

One permanent, append-only **record of activity**: who did what, when, involving which materials and energy. An account's displayed standing is a continuously recomputed projection of that log.

#### What never goes in the log: financial instruments

> **Stocks, bonds, currencies, crypto-tokens, options and other financial claims never appear on any ledger.** They are exactly the abstract, issued quantity A1 excludes, because they are not matter and not energy.

**What is recorded is the *material* the claim is a claim upon** — a factory, a building, a piece of land. That material's debit sits on whoever physically holds or operates it (§3.2: the embodied material discharges on transfer, the making-hours split by holding time, §4.5). It never sits on the paper.

**A factory that is owned through shares still has its material debit.** It stays on the people who operate the factory, divided by how long each has been there.

##### An example, with the numbers

**The effect was measured.** Entering the previously wealthy into the books material-only collapses the observed inequality tail by about three orders of magnitude against their paper net worth — money wealth reaches roughly 10⁶ × the median, while material consumption reaches roughly 670 × (§5, `06-simulation/scenario-suite/q4_locked_ledgers.py`).

**The reason is not a rule. It is that consuming physically takes time, and nobody has more than 24 hours in a day.**

<!-- tag: fnd-s3-2 -->
### 3.2 The two kinds of debit — and the two components of property debit

![The debit taxonomy: DEBIT as a vector splits into property debit and consumption/pollution debit. Property debit has three components — embodied material, which is dischargeable on transfer; creation-cost or labour, which is holding-time-split and permanent per holder; and the pollution of the thing, which rides the object: what its own material gave off in becoming it, and what it will give off when it is used. Consumption and pollution debit is never discharged and stays on the causer. Two rules cut across every branch: the self-work identity and non-cascade.](../01-wiki/assets/debit-taxonomy.svg)

*Schematic of this section (§3.2, §3.3 and §3.4), embedded from the wiki master page `01-wiki/debit-taxonomy.md`. The prose below is authoritative; the diagram is the map.*

**Property debit — a *current-holdings* term.** It has two components that behave differently on transfer:

- **Embodied-*material* debit — dischargeable.** The atoms you hold. Transferring the object releases it entirely; the material rides the object to the new holder.
- **Creation-cost / labour debit — holding-time-split, and each holder's share is *permanent*.** The hours that *made* the object do not vanish when you pass it on. Your share is set by how long you held it (share = your holding-duration ÷ total holding-duration over the asset's life, §4.5), and it stays on your ledger, diluting but never zeroing, after transfer. *(Worked case: a 500,000-hour house held 10 years, then transferred, leaves ≈250,000 hours on the seller once the next holder has held it an equal span — the holding-time share, permanent.)*

- **Pollution that belongs to the object rides it too.** That is what the object's own material gave off in becoming it, and what the object will give off when it is used (§3.4, lines 3 and 4). It moves with the object in full, as the material does. This is the third branch of the diagram.

- Work done on property *increases* the property's creation-cost debit, **provided the holder accepted the work** (§2.7). A stranger who paints a fence unasked for 6 hours adds 0 hours to the holder's debit. The 6 hours meet no published evidence rule either, so they credit 0 hours (§4.2).
- **The self-work identity holds *for the holding period*:** while you hold a thing, a repair earns credit for the labour exactly equal to the property's debit increase — net zero, excluding materials/energy consumed. This is what makes property a burden rather than an engine. On transfer, the material leaves and your holding-time share of the creation-cost persists (§4.5) — you were credited for real work and bear your time-proportional share of the resulting debit; no rent, no appreciation, nothing earned without working.
  - *Corollary — subsistence.* Growing food and eating it yourself is the same identity: the farming labour credits you, the food has that debit, consuming it returns the debit to you. **Net zero on labour, net cost on materials and energy consumed.** No special rule is needed; the existing identity already answers it.
  - *Staying alive is not this case.* The identity is about hours that go into a thing. The hours of self-care go into no thing, so no thing's debit rises by them (§2.2, §4.5). Cooking a meal for oneself is self-care where the network's list for the baseline credit covers it. Those hours are in the baseline credit, and they are not claimed here a second time (§2.3, §5.1).

**Transfer does not require a participant — and cannot be escaped by finding a non-participant**. Handing an object to someone outside Aequitas produces no event, so the record still shows *you* as holder: you keep its full debt-load. Handing it to someone inside Aequitas starts the new holder's holding-time accruing, so your share begins to dilute. There is no exit through a non-participant — the ledger only lightens when a real holder takes the thing on. (Effect: used goods enter cheap for the new holder — near-zero holding-time — and grow heavier the longer they are kept.)

**Consumption / pollution debit — a *permanent-history* term. Never discharged.**
- Locked into the record forever, **on whoever caused it.**
- But its **weight floats** with the current cost of mitigation (§3.6).

<!-- tag: fnd-s3-2a -->
### 3.3 Debit is a vector, collapsed on demand

A debit is **not one number.** It is a bundle of physical quantities — kilograms of a substance, joules, labour-hours, cubic metres of water, land-area-years — stored separately in the log and combined into a single comparable figure only when someone needs to compare two things, via the current weighting model.

This is A3 (non-fungibility) and A6 (derived, not stored) working together: the physical record is what implementations must agree on; the collapse is what they may differ about.

> **One rule follows immediately: any division of a debit — across co-products, across a team, across anything — is computed on the vector, per dimension, *before* collapsing.**
>
> Divide the collapsed number instead, and whoever maintains the weighting model controls every allocation in history without anyone seeing it happen. Divide per dimension, and the split does not depend on the weighting at all: two communities running different weighting models compute the same split, and disagree only about what it weighs. This closes one route into OP-10 (weighting governance).

<!-- tag: fnd-s3-2b -->
### 3.4 Pollution from making stays with the maker; pollution from using belongs to the user

**Four lines govern every case, and one idea is behind all four: pollution goes with the thing that causes it, to whoever uses that thing up.**

> **1. Pollution from what a maker uses up to make a thing stays with the maker, permanently.** The maker is the last user of its fuel, its power and its chemicals, so this is line 2 applied to a maker. That pollution never attaches to the thing the maker sells, and it never reaches a buyer.
> **2. Pollution caused by *using* a thing belongs to whoever uses it.**
> **3. A thing that will pollute when it is used has that future pollution as part of its debit, in physical units, and it moves with the thing.**
> **4. Pollution that a thing's own material gives off in becoming that thing is part of the thing's debit, and it moves with the thing.**

**Line 1, in three cases.**

- The **farmer** keeps the pollution-debit of the fertiliser runoff. The farmer spread the fertiliser, so the farmer used it up. The person who buys the groceries does not take it on.
- The **gold mine** keeps the pollution of the fuel, the explosives and the chemicals it uses up. The owner of the jewellery does not take it on. The waste rock is a different record, and line 4 covers it (below).
- The **refinery** keeps the emissions of running the refinery. Whoever buys the petrol does not.

**Line 4, in one case, with the numbers.** Cement is made by firing limestone. The limestone itself breaks down in the kiln: CaCO₃ → CaO + CO₂. By the weights of the atoms, 100 kg of limestone gives 56 kg of lime and 44 kg of CO₂. The kiln also burns fuel. *(The fuel figure is illustrative.)*

- **44 kg** of CO₂ is given off by the limestone as it becomes lime. It belongs to the cement, and then to whoever holds what is built with it (line 4).
- **30 kg** of CO₂ is given off by the fuel that heats the kiln. It stays with the kiln's people, permanently (line 1).

**In plain words: the maker chose the fuel and could have chosen another, so the fuel's pollution is the maker's. No maker can put this lime into cement without setting the 44 kg free, so that pollution belongs to the product.** A maker has a reason to run a clean process. A buyer has a reason to choose a product that pollutes less by its nature.

##### The test for line 4

> **A release is the thing's own when it is made of the thing's own material, and the make-up of that material fixes the amount.** What a maker uses up to run the process is the maker's (line 1).

**In plain words: no maker of that thing can avoid making it, whatever fuel or method they choose.**

| | The rule | Why |
|---|---|---|
| **The ceiling** | The amount is at most what the material's make-up fixes: 44 kg of CO₂ for every 100 kg of limestone. **A release above that came from something the maker used up, and it falls under line 1** | Without a ceiling, a maker could report its fuel's pollution as the product's, and the debit would leave with the goods |
| **The record** | What rides the thing is what was measured as released. **A release that a maker captures is not recorded** | A record of CO₂ must come from a measurement of CO₂ (below) |
| **Counted once** | The part that rides the thing is not also on the maker | A ledger walk counts a parcel once (§3.8) |
| **Where the make-up fixes no amount** | The amount is a number the network publishes, with its method and its uncertainty | It is a cost constant, and §3.7 governs it |

**Four cases against the test.**

| The release | Made of the thing's own material? | Does the make-up fix the amount? | Whose |
|---|---|---|---|
| CO₂ from limestone as it becomes cement | Yes | Yes: 44 kg for every 100 kg | **The cement's** |
| CO₂ from coke in a blast furnace | **No.** The carbon is the coke's, and the coke is used up. A furnace that uses hydrogen gives off water | — | **The steel maker's** (line 1) |
| Waste rock from gold ore | Yes | Yes: the weight of the ore, less the weight of the gold | **The gold's** |
| Methane from cattle | Yes: its carbon is the feed's, and the feed becomes the animal | **No.** It changes with feed and breed | **The beef's, at a number the network publishes** |

**Worked, for the gold.** Ore that holds 1 gram of gold in every tonne leaves about 1 tonne of waste rock for every gram. A ring of 10 grams has about 10 tonnes of waste rock in its record, and that record goes to whoever holds the ring. The mine's fuel and chemicals stay with the mine's people. *(Illustrative ore grade.)*

**The name of a product does not enter the test.** A steel maker cannot pass it by calling the product "blast-furnace steel", because the test reads where the carbon came from and not what the product is called.

> **Where the make-up fixes no amount, the published number is a lever.** A network that sets cattle methane low moves debit off every buyer of beef at once. That is the understatement drift of §3.7 (OP-24), in one more place.

**Line 2, in three cases.** Transport fuel and its pollution stay with whoever held the fuel parcel and burned it. A driver owns the tailpipe, not the carmaker. And whoever burns the petrol owns the CO₂ that burning releases.

**Held the parcel, not caused the journey.** The party who benefits from a journey is not the party the books can read. The party who held the fuel is (§3.8). So a shop that fuels its own van and delivers to customers takes on every gram it burned, and the customers take on none of it. A customer who instead drives to the shop in their own car burned their own fuel, so that journey is theirs by the same rule and by no separate one.

**An organisation is not the end of the line.** Fuel bought by an organisation and burned by its members is debit on the organisation, which is at all times its members' debit, divided by the hours each worked (§3.5). It cannot be tagged onto the goods that the journey moved.

**Line 3 is the bookkeeping, and it is what makes line 2 workable.** A purchase is an event the books already see. A combustion mostly is not. So the future emission is recorded at the hand-off, in litres, and it stays attached to the litres. Sell the fuel on, and it goes with the fuel.

> **The debit rides the parcel, and handing on the unburned parcel is the only thing that sheds it.** Once the fuel is burned the debit is consumption debit on whoever burned it, and §3.2 already makes that permanent.

##### An example, with the numbers

Someone buys **40 litres** of petrol. Burning a litre releases about 2.31 kg of CO₂. *(The remediation cost below is illustrative, not sourced.)*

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

<!-- tag: fnd-s3-2b-realtime -->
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

<!-- tag: fnd-s3-2c -->
### 3.5 An organisation's debit is its members' debit

**Terms used here.** An **organisation** is any account that is not a single verified human: a business, a co-operative, an institution, a public body. A **member** is a person who works for it during the period in question.

> **An organisation's account is a view of its members' positions, not an owner of them. Every debit an organisation's members caused while acting for it is, at the same time, their own debit, divided among them in proportion to the hours each worked for it.**

**The scope is *acting for it*.** A member burning the organisation's fuel on the organisation's route caused a debit jointly, because the organisation's members decided together to run that route. A member who burns their own fuel on their own errand caused it alone, and §3.2 puts it on them alone.

**Why the debit is divided.** Only the driver's foot was on the pedal. But "the person who caused it" is more than one pair of hands. The route existed because ten people organised it, and every one of them acted. Naming the driver alone would be picking the last person in the chain, which is not what A1 says.

**Why this follows from A1 (materialism of cost).** Under A1, cost attaches to whoever acted, and only people act. A co-operative never lifted anything, drove anything, or burned anything. Its members did. So an organisation cannot be the final holder of a debit, for the same reason a barn cannot (A5, §4.5) and a power station cannot (§3.4). The organisation is a bookkeeping convenience. The people are the causers.

**The same basis is used in two other places.** A team's debit is shared by hours worked, and not by rank (§6.1). The backing for a task is shared by hours worked on the task (§4.6).

**A member takes on a share because the member authorised it.** A person who buys for an organisation is a proxy: they take things on for other people. Each member gave consent when they joined, and the membership record is the evidence (§2.7). A network needs that evidence before it records a purchase made for other people. A person who never authorised the purchase takes on 0 hours of it.

**Closing an organisation is therefore not an event that moves anything.** There is nothing to distribute at the end, because nothing was ever held anywhere else. Dissolution has no effect on any ledger.

#### An example, with the numbers

Ten people each work **2,000 hours** in a year for one co-operative. The co-operative takes on 24,000 hours of debit that year.

| | |
|---|---|
| Total member hours | 10 × 2,000 = **20,000 h** |
| Each member's share of the hours | 2,000 ÷ 20,000 = **10%** |
| Each member's share of the debit | 10% × 24,000 = **2,400 h** |

**Now close the co-operative and open a new one with the same ten people.** Each member still has 2,400 h of debit. Repeat the year, and each has 4,800 h. After ten rounds each has 24,000 h. The count never resets, so closing the co-operative escapes nothing.

#### What this rule does not divide

**The cost of making a durable thing**, such as a hospital building, a plant or tooling. That is property debit on the thing. It is shared by holding time, so a new member takes on about zero (§4.5). This section divides consumption and operating debit only.

**A member's own credit.** Credit never moves (A3). Each member is credited their own hours, whatever the organisation does.

> **This is a declared convention, and not a measurement** (§2.8). Hours worked leave no trace pointing at any particular debit the organisation took on. Hours are chosen because they add no new lever — they are already recorded for credit, already capped at 24 a day by IC-7, and already the basis §6.1 and §4.6 use. A different basis, such as an equal split or a seniority weighting, would be a new thing to game.

<!-- tag: fnd-s3-3 -->
### 3.6 Retroactive re-weighting

When science improves, **every affected ledger in history recalculates.** Cheaper CO₂ mitigation makes everyone's past fossil use weigh less; a newly discovered occupational harm retroactively adds debit to the products made by the process that caused it.

This is the engine of fecundity: **the system permanently rewards better measurement of reality.**

**Re-weighting applies to allocation splits, not only to mitigation weights**. New process science re-splits historical joint production the same way new mitigation science re-weighs historical emissions. A conservative early estimate is not a permanent verdict on anyone — no inaccuracy in this system is irreversible, which is the general answer to "what if the early numbers are wrong."

**Re-weighting is also *stock-dependent*, not only technology-dependent**. A pollutant's weight floats with the ambient stock of that pollutant, not merely with the state of mitigation technology. First, the pollution baseline:

> **A flow is a *pollutant* only above the rate at which the natural world remediates it unaided.**

Steel produced only as fast as old steel rusts back to iron-oxide is in equilibrium and is not a pollutant. CO₂ emitted only as fast as the planet absorbs it — stable ppm, no warming — is at the pollution baseline and is not a pollutant. A compostable container has no material pollution-debt, because it dissolves without human intervention in reasonable time.

Above the pollution baseline, the weight tracks **total remediation** — removal *plus* the escalating, nonlinear damage a unit does while resident — so:

- As excess CO₂ **rises**, there is more to remediate per unit, and every historical record of CO₂ re-weights up.
- As the stock is **drawn down**, those same records re-weight down.

Two consequences. **(1)** This is one mechanism, not two: atmospheric CO₂ and solid waste in a landfill are the same stock-dependent rule (§3.10). (2) It makes collective remediation individually rational — cleaning the commons *retroactively lightens every holder's own pollution-debt*, so environmental remediation pays the people who funded it, backwards through their history. A holder charged for others' current emissions is only ever charged for *their own* units, at a rate that reflects the collective damage — proportionality, not collective punishment.

> **The transaction-time rule.** Because figures move, the consumption gate must not. `D ≤ ρ·(C + P)` is evaluated at the moment of the transaction. A later re-weight, re-split, or coverage revision changes what a person may take on in future; it never retroactively invalidates a completed act.
>
> Without this, a dynamic ledger implies retroactive liability — a revision could make a past purchase an offence — and no one should adopt a system that does that. Re-weighting corrects *the record of what things cost*; it does not reopen *what people were permitted to do* under the record as it then stood.

<!-- tag: fnd-s3-3a -->
### 3.7 Cost constants, and who checks them

> **How a cost constant gets audited is a trust-network design problem, not a foundational one.** This section states the problem and the properties any answer must have. It does not supply the answer.

#### The problem

**Terms.** A cost constant is a published number saying what a process takes — the energy to smelt a tonne of aluminium, the hours to remediate a tonne of CO₂. Re-weighting is §3.6: when a constant improves, every record computed from it recalculates, backwards through history.

**So whoever publishes a constant sets every figure in that sector, for all time.** That is the largest capture surface in the system.

**The pressure on a constant runs one way.** Where a constant overstates a debit, every person who has that debit wants it corrected, and it is corrected quickly. Where a constant understates a debit, a correction makes every subscriber's ledger worse, so nobody asks for it.

**The result is systematic drift toward under-costing.** It is the observed failure of every carbon-accounting regime so far, and no equation breaks when it happens (OP-24, understatement drift).

**One channel is closed.** There is no market-dominating firm to fund a favourable result, because A5 (cost, not price) removes the profit that pays for captured science today. The Enron-shaped failure cannot operate the same way here. That is real and it is not sufficient.

**Audit by a rival sector is one pressure. It is not a mechanism.** A rival gains more from a generous figure of its own than from paying for a correction that every rival shares. The largest constants, such as the ambient stock, have no rival at all.

#### Whose problem it is

**A network cannot operate without answering this**, and no two networks will answer it the same way. That is the §2.9 test: state what must be true, never how to build it. The same ruling was made for privacy practice (§4.7).

> **Auditing cost constants is one of the problems a trust network exists to solve.** How it does so — who replicates, how replication is commissioned, what triggers a review, how a contested constant is handled while it is contested — is the network's design, published and checkable like everything else it does.

**Design requirements. An implementation must be able to show how it meets each of these.**

| # | What must hold | Why |
|---|---|---|
| **1** | **Two unaffiliated replications before a constant may re-weight history.** | Retroactivity is too powerful to trigger from a single source. |
| **2** | **Every constant is published with its method, its version, and its uncertainty interval.** | A constant nobody can re-derive is an authority assertion. Without an interval, "how well is this known" has no answer. |
| **3** | **Review is triaged by magnitude × concentration of beneficiary**, never by magnitude alone. | A materiality threshold alone helps an attacker, whose job then becomes making a falsification look immaterial. |
| **4** | **A network's membership composition is public.** | **A network concentrated in the sector it audits is captured by construction.** This makes capture a *detectable screening property* rather than a rule anyone enforces. General-membership networks are structurally sounder than sector-specific ones. *(The co-op form does not fix this: the conflict is directional, not monetary — Arthur Andersen was paid by Enron, and a client-owned Andersen would have been worse.)* |
| **5** | **The network states which constants it has not reviewed, and how old each reading is.** | The floor rule (§4.4) applied to weights: an unreviewed constant is a floor on confidence, never a value. |

**Everything in §3.6's stock rules is governed by these too** — the natural-remediation baseline and the ambient-stock measurement are the largest levers in the model, and they are constants like any other.

**And coverage figures are governed by these with full force.** A mis-set energetics coefficient changes what a recorded flow *weighs*. A mis-set coverage figure — the *N*, *Y* or *Z* of §4.4 — changes which flows are deemed to exist at all.

> **Coverage has something weights do not: two parties with a private interest in getting it right.** The instrumented producer, materially harmed when undocumented produce prices too cheaply, and the dark producer, who cannot transact inside the system until they onboard (§4.4). Neither requires the residual to be allocated to anybody, which matters, because it is not.
>
> **This is why OP-24 is narrower than it looks: the audit of *extent* has interested parties; the audit of *weight* does not.** That asymmetry is the useful thing this section knows.

#### What is not scoped out

**The requirement stays here even though the mechanism does not.** A4 (no externalities) requires every cost to be accounted to whoever caused it. It does not require the first estimate to be right — §3.6 already makes every figure a dated reading that improves. But systematic, uncorrected drift is costs escaping, and that is an A4 failure.

> **So a network that cannot show how it audits its constants is not conforming. It is not free to have no answer.**

**Left to each network.** The five requirements above are what a design is judged against. They do not show that a design meets them (OP-24, understatement drift).

<!-- tag: fnd-s3-4a -->
### 3.8 Joint production

#### Resolution is opportunistic

**Resolution.** Record what is known; estimate the rest from averages; refine forever. If someone commutes daily, estimate from cohort averages; learn which car they drive and it sharpens. All of it revisable.

**Allocation is a resolution problem, and only in one direction.** A joint process's cost is not divided at all (§3.8). What resolution changes is which steps a co-product is charged for, and a finer reading can only ever charge it less. So better instruments improve a figure without anybody choosing anything.

**What is genuinely not resolvable is dividing a quantity the process never divided at all**: shared overhead, which §4.5 puts on the asset, and joint responsibility across a team, which §3.5 divides by hours worked.

> **The distinguishing test is whether the divided thing left a physical trace.** Where it did, measure. Where it did not, first ask whether it has to be divided at all — and if it does, declare a convention (§2.8) and say so.


#### What the problem is

Some processes produce several things at once from one pool of inputs. A steer eats feed and yields beef, hide, tallow, bone, manure, and methane. A refinery heats one stream of crude oil and yields petrol, diesel, jet fuel, heavy fuel oil, and coke. A combined-heat-and-power plant burns gas and yields both heat and electricity.

**These are called *joint products* or *co-products*.** One process, one bill of inputs, several outputs. The question is how much of that bill is in the record of each output.

#### The rule

> **A joint process's cost is not divided. Every co-product has the whole cost of the process it came through, read against its own output mass.**

**Terms used here.** A **co-product** is one of several useful things one process makes at once. **Output mass** is what a scale reads at the fence. A step's **passage** is whether a product went through it — a binary fact off the plant's own flow sheet, never a share.

**Why there is nothing to divide.** The energy a refinery burns is not spent partly on the petrol and partly on the asphalt. It is spent entirely on both. Take the asphalt away and making the petrol still costs the same energy. So no fraction of that energy belongs to the petrol, and any number claiming to be that fraction was invented.

##### An example, with the numbers

One process takes in 500 kg of materials, **100 MJ** of energy and **10 h** of labour. It puts out 100 kg of co-product A, 300 kg of co-product B, 50 kg of pollutants and 50 kg of inert waste.

| | Energy | Labour |
|---|--:|--:|
| **Co-product A**, 100 kg | 100 ÷ 100 = **1.000 MJ/kg** | 10 ÷ 100 = **0.100 h/kg** |
| **Co-product B**, 300 kg | 100 ÷ 300 = **0.333 MJ/kg** | 10 ÷ 300 = **0.033 h/kg** |
| **Pollutants**, 50 kg | see below | — |

**The 50 kg of pollutants came out of the 500 kg of materials, so they are the products' own** (§3.4, line 4, where the materials' make-up fixes them). They are recorded the way the energy is: whole against each co-product's own mass, 0.500 kg for each kg of A and 0.167 kg for each kg of B, and a ledger walk counts the 50 kg once. The pollution from the fuel behind the 100 MJ is a different record. The producer used that fuel up, so it stays with the producer, permanently (§3.4, line 1).

**The producer ends level.** They hold the process's whole cost and discharge it to each buyer as each co-product is handed on. The pollution from what the producer used up does not move.

> **A2 is why this problem has an answer at all.** Every other attempt had to pick one unit of account and defend it: split by mass and energy-heavy outputs read as free; split by energy and heavy outputs read as free. A2 removes the choice, because every physical quantity in the ledger is a stand-in for the hours it takes to produce or clean up. The universal is the denominator, not the carrier. Here it goes further: with no split to compute, no basis has to be named at all.

#### Reading a chain more finely changes the figures one way only

**A process can be read as one opaque block, or as a chain of steps. Both describe the same thing, and the total labour, energy and pollutants are identical, because they are inputs.** What changes is which steps a product is charged for.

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

A run on 1,152 pairs of product and reading, across two cases, found no exception.[^chain-resolution]

#### The arithmetic only works because a debit is a record, not an amount

**Two co-products that each have the whole process cost do not put twice the cost into the books** (A3, non-fungibility).

> **A debit is a pointer at an identified parcel, not a quantity.** Co-product A's 100 MJ and co-product B's 100 MJ point at the same 100 MJ — one supplier, one delivery window, one record.

> **So a ledger walk is a union over identified parcels, never a sum. A parcel reached by two paths is counted once.**

**Where that identity comes from is stated below**, under *Where a parcel's identity comes from*: a mix and a split are events, and each one creates the parcels it produces.

##### An example, with the numbers

**One buyer takes both co-products from the worked example above.** A's record says 100 MJ, parcel `E-8841`. B's record says 100 MJ, parcel `E-8841`. The buyer's `D` gains 100 MJ. One parcel, named twice.

**Two different buyers who take one each take on 100 MJ each, and neither ledger is wrong.** §3.9 already rules out adding them: *sums are not meaningful; two separate numbers are.*

**A sum in place of the union overstates.** Across 128 readings of one refinery, the union returns the chain total every time. A sum returns 111 different answers, and the highest is 7.00 times too high (conformance requirement 10b).[^chain-resolution]

#### Where a parcel's identity comes from

**The union rule counts a parcel reached by two paths once. That works only while both readings name the same parcel. This says what makes the name exist.**

**Terms used here.** A **parcel** is one delivery or one holding of one substance, with one record. A **mix** joins two or more parcels of the same substance into one. A **split** divides one parcel into parts — a tank into drums, a tank into a pipe running to a workshop.

> **A parcel's identity is created by an event and is never assumed.**
>
> **A mix is an event. It creates a new parcel, and the new parcel points back at every parcel that went into it.**
> **A split is an event. It creates a child parcel for each part, and every child points back at its parent.**

**So two parcels that have been mixed no longer exist as two.** Any product drawn from the mixture names the mixture, and two products drawn from it name the same thing. There is nothing left to be uncertain about.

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

**Both are one process with several things coming out of it. They are not the same shape, and using the wrong rule inflates a figure.**

| | **Joint production** | **A split** |
|---|---|---|
| The case | One process, **different** outputs — petrol and asphalt | One parcel, **the same** substance, in parts — a tank into drums |
| Was anything divided? | **No.** The energy was spent entirely on both | **Yes.** The parcel was physically divided |
| The rule | **Nothing is divided.** Every output has the whole process cost against its own mass, and a ledger walk unions them | **The parcel's debit vector divides by mass, per dimension, before collapsing** (§3.3) |
| Why | There is no fraction to find (§2.8) | **Mass is a physical trace, so the split is measured rather than declared** (§2.8) |

**Using the joint-production rule on a split gives the wrong answer by the ratio of the whole to the part.** Ten kilograms drawn from a hundred-kilogram tank would have the whole tank's 212 MJ instead of 21.2 MJ. That is ten times too high, and at a one-kilogram draw it is a hundred times too high.

**The children's shares add back to the parent**, so the union still returns what went in (conformance row 10c).

##### One holding with parts of several co-products

**The union rule covers a whole co-product, and the split rule covers part of one. A holding can contain parts of several, and both parts point back at the same parcels.**

> **For each parcel, a holding has the parcel's cost times the largest mass fraction of any one co-product, among those that passed through it.** The pieces of one co-product add before the largest is taken. What the holder has consumed stays in the count permanently. Conformance row 10i.

**Terms used here.** A co-product's **fraction** is the mass of it in the holding divided by the whole output of it. **The count** is everything the account holds now plus everything it has consumed.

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

**One case remains: a plant mixed two parcels and did not record the mix.**

> **That is a missing record, not an unknowable fact.**

**It goes where a missing record already goes.** Conformance row 7 requires everything the books track to have a beginning and an end, and a parcel with no mix event behind it has no beginning. The integrity checks find it, which is the same route a false claim about which steps a product passed through already takes.

**What this is not is a licence to publish nothing.** A producer who cannot resolve identity has an unlogged event to find, and the arithmetic says so.

##### The records this needs

**A process plant meters these flows now.** Tank levels, transfer volumes and pump duties are read in ordinary operation, at the instrument rung of §4.3. So this rule asks a plant to publish records that it already keeps.

**Every mix and every split is an event, so the log is larger.** A union walk is one pass over the chain of parcels. A full re-weighting pass (§3.6) was measured at about a third of the cost of a record-check pass, where each event has 3 physical quantities, and at the same cost where each has 10.[^recompute-cost]

#### What stops a producer understating

**A producer has no margin to protect** (A5). A lower figure still improves the producer's own ratio of debit to credit, so a reason to understate remains (§3.7).

**This rule leaves no model to choose.** What a producer can still misstate is a step passage: a claim that a product left the chain before work that it really used. That is a false record.

**Totals do not catch a false step passage where another product still passes the same step.** The power bills, the intake weights and the output weights all still agree.

> **A step-passage claim is checked by a mass record made on a different path, at a boundary that the claim crosses, by an instrument that the producer does not control** (§4.3, §4.4).

In a run of false claims on a shared step, the check of totals caught 0 of 19. A mass meter that the producer did not control caught 99.7% to 100%, at 0.5% to 2% meter noise.[^false-passage]

**Left to each network.** Whether such an instrument can sit at a plant's boundaries, and who holds it (§4.3).

#### One thing the cost may never do

> **Cost may not follow demand or desirability.**

**A worked case.** A steer yields roughly 1% of its carcass as tenderloin and roughly 5% as material for hamburger. Tenderloin is sought-after; hamburger is not.

**Neither figure moves because of that.** The cost each has is the whole process's cost against its own mass, and nothing in that arithmetic reads what anyone wants.

Two reasons the ban stands:

1. **Two identical steers in two towns would otherwise have different costs**, because the towns want different cuts. The same physical process would produce two different figures. That fails universality (§2.1).
2. **It would ration the scarce cut by who can absorb the larger debit**, which is rationing by standing — the mechanism A5 (cost, not price) and §6.1 remove.

**Output mass is physical, and a scale reads it.** So a smaller output reads dearer for each kilogram, because the same whole process stands behind less of it. The same animal gives the same figures in every town. Who receives a scarce output is a distribution question, settled by a queue, a lottery, or pledge-priority where the thing is handed over (§5, §4.6). How many cattle are raised is answered by pledges and signals (§4.6).

#### Four things that follow

- **Waste outputs are co-products like any other.** Manure and methane have the process cost against their own mass, like everything else. A step no product passed through reaches no product and stays with the producer (§3.4).
- **The process sets an output's cost; its fate sets its ledger character.** Manure is pollution debit in a lagoon, a co-product in a biodigester, and a measured fertiliser offset when spread on a field. The record of what happened to it already captures this — everything the books track has a fate, which is conformance requirement 7.
- **Labour needs no convention.** The farmer's hours are the process's hours, and every co-product has them against its own mass, exactly as the energy does. Nobody's credit is affected: a worker is credited their own hours (§4.5).
- **Negative cost shares do not arise.** Nothing is inverted and nothing is subtracted, so [Steedman's negative-value result](https://www.scienceopen.com/hosted-document?doi=10.13169/worlrevipoliecon.14.1.0063) does not transfer.

<!-- tag: fnd-s3-5 -->
### 3.9 The books never balance — and must not

Every real process dissipates. Credit records useful work; debit records material and energy consumed plus pollution. **Aggregate debit therefore exceeds aggregate credit permanently and by construction.**

**This is the second law of thermodynamics in the ledger.** A material-flow accounting that balanced would describe something physically false.

Two consequences:

1. **No mechanism may require global balance.**
2. **Sums are not meaningful; two separate numbers are.** Ratio (debit:credit) measures *efficiency* — how much you consumed per unit contributed. Absolute credit measures *contribution*. Neither substitutes for the other: a pure-ratio metric is infinite for a newborn and is gamed by ascetics who minimize both sides; a pure-sum metric ignores waste entirely.

**What is scarce is material, energy, and the hours that people can work.** A network credits more hours than people can work on products and services, because the hours that keep a person alive are credited to every person on every day (§2.3). So credited hours do not measure what an economy can make. Deployable hours do: the share of people who are of working age, times the share of them who work, times the hours each one works. One test set deployable hours against the 1,380 h a year that a median US lifestyle takes. The ratio was 0.43 to 0.87 by the US production method, and 0.50 to 1.04 by the methods of Germany, Japan, France and Sweden, which take 0.84 to 0.87 of the US hours.[^deployable-hours] A method that wastes more reads dearer in the ledger (A4, A5), so the accounting favours the method that takes fewer hours.

> **What the 1,380 h/yr figure is, and what it is not.** It is today's median US consumption: the hours of other people's work that a median American adult's yearly consumption takes, whoever takes them on. It is one reading, in the same way `F` = 10 h/day is one reading. It is not a fact about any one person's ledger.
>
> **How much of it lands on a ledger depends on the network's essential list.** Care on that list adds no debit to the person who receives it (§4.2, §4.5). Healthcare is 218 of the 1,380 hours. A network whose list has no care reads 1,380. A network whose list has all care reads 1,380 − 218 = 1,162.[^median-lifestyle] Schooling and other services on a list come off in the same way.
>
> **It is not the essentials basket `E`** (§5.3). It describes what Americans consume now, including care that is excessive and care that is missing. What an adequately provided person needs belongs in `E`.

**Why this does not collapse the economy, where a currency would.** In a monetary system, aggregate debt exceeding aggregate money is a solvency crisis — debt-deflation, spiral, collapse. Here there is no creditor to be made whole, because credit is non-fungible and never moves (A3). Permanent aggregate net-debit is simply the correct description of an economy running on a thermal gradient.

<!-- tag: fnd-s3-6 -->
### 3.10 End-of-life, recycling, and product-as-pollution

An object's life does not end when it stops being useful. Three rules govern what happens then.

**1. End-of-life is consumption if unwanted.** No one can be forced to receive an unwanted asset and its debit (§3.4). But whoever *does* accept an object accepts the property-debit that rides with it. If nobody will accept a worn-out asset, its last holder has consumed it and holds its end-of-life debit forever, as if it were food. This produces three clean incentives, none of them altruistic:

- Prefer durable, repairable goods over cheap disposable ones — you will eat their end-of-life debit.
- Maintain what you hold — a cooperative is better off servicing its equipment than running it to failure.
- Pledge toward remediation and recycling — because doing so *lightens your own* accumulated pollution-debt (§3.6).

**2. A discarded product is itself a pollutant.** A non-functional object sitting in the environment is a pollution-debt for as long as it persists, borne by its final holder, weighted by the stock rule (§3.6). This is the same quantity §3.4's third line already had riding the object, arriving at the end of its journey. It is recorded once, not twice. A plastic bottle in a landfill raises the remediation cost of plastic; recycling or atomizing it discharges that debt and lowers every future unit's burden. A compostable object generates none of this, because nature remediates it unaided (§3.6, the pollution baseline).

**3. Recycling traces material forward — but not the pollution of earlier makers' processes.** The material of a recycled object keeps its accumulated *property*-debit (the atoms went forward, §3.8). That includes the pollution that belongs to the material itself (§3.4, line 4), which is recorded once and goes forward with the atoms. It does not have what earlier producers used up to run their processes, because that pollution stayed permanently on each producer (§3.4, line 1). So recycled steel keeps the record that its atoms already had and adds no new one: using it commissions no new extraction and leaves no new waste rock. Recyclers are credited as any maker is: their hours count when a receiver takes the recycled output (§4.6), which re-enters as a low-cost co-input (§3.8). Remediation that has no output to hand on, such as cleaning a river, has no receiver unless a city or a network gathers consent for it. Without one, it earns the backing that people pledged for it, and no credit (§4.6).

**Left to each network.** Rules 1 to 3 count lawful disposal correctly. They do not stop a person who abandons an object in secret to escape its end-of-life debit. To find who left it is the network's work (OP-25, illicit dumping).

<!-- tag: fnd-s3-7 -->
### 3.11 Land is not owned; a building has a remediation debt

Land cannot be *owned*. A building does not sit on property it holds title to — it **occupies a bounded space relative to the Earth**, and that occupation is itself a debit.

> **Every structure has a *remediation debt* — the cost to restore its bounded space to its natural state** (strip lead paint and contaminants, remove the foundation and buried piping, refill the excavation, restore native soil and wildlife). It is a property-debit on the structure's holders, weighted by the stock/remediation rule (§3.6), and it behaves like the end-of-life debit of §3.10: it is only discharged to zero by actually remediating the space.

Two things persist regardless of remediation: the structure's **construction and maintenance** debts (§3.2, §4.5) stay in the entity record forever — remediating the land clears the *occupation* debt, not the record of what was built. And the holder bears only what *they* effected: original-construction pollution and human harm stay on the original causer (§3.4), never transferring to a later occupant.

**Governance rides existing machinery.** The remediation cost is a mitigation-cost estimate under the §3.6 stock-dependence rule and is governed by §3.7 — no new capture surface, and no new answer either: it inherits OP-24 unsolved.

**Left to each network.** What the natural state of a bounded space is, where the space has been a city for centuries (a plot in Manhattan). It is a convention with a measurable basis, like the pollution baseline of §3.6, and §3.7 governs it.

---

<!-- tag: fnd-s4 -->
## 4. What a trust network does

<!-- tag: fnd-s4-0 -->
### 4.0 What a trust network is, and what this section covers

**Aequitas is a set of principles about how cost is counted. It is not an organisation, it has no members, and it cannot do anything** (§2.9). It is a system in the same sense that capitalism is a system. Banks and firms carry out capitalism. Trust networks carry out Aequitas.

**Everything in this section is work that a trust network does.** Where a rule reaches across two networks, the text says so.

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

**1. Each network keeps its own books, and no book is ever added to another book.** Networks are laboratories rather than banks. Their business is getting the numbers right. They often draw on the same outside evidence, such as a haulier's logistics database, a published paper, or a government survey, and it helps all of them when they do. What a subscriber sees is one network's best current approximation of the truth.

**2. A transaction happens on exactly one network, and the seller chooses which.** *"We do not take Network B here"* is the same sentence a shop says today about a card scheme. The seller's reasons are their own. The transaction is recorded on the network the seller accepts, and is absent from the other. That choice is how networks compete for subscribers, and it is the one discipline on a network's settings.

**3. A network can end.** If Network A collapses while Network B continues, the transactions recorded only in A are forgotten, unless B recovers A's database. Recovering it is the same act as a merge in which all of B's rules were kept (§4.8).

#### What this section covers

**Eight things a trust network does, in the order it does them.**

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

---

<!-- tag: fnd-s4-1 -->
### 4.1 It gives each person one account

> **1. Inside one trust network, one verified human holds exactly one account.**
> **2. Participation is voluntary. Coverage is not.**

**Rule 1 is a rule each network applies to its own membership.** It is not a claim about a register of all humanity, and no such register exists. A network needs the rule because an account is where a person's ledger sits, and the ledger is where the consumption gate is checked (§2.5). Two accounts for one person would check one life against that consumption gate twice. Stopping one person from presenting as several is called Sybil resistance, and how a network achieves it is that network's own design (§4.3).

**Rule 2 means a network estimates the people it cannot see.** Leaving a non-participant out of the books entirely would produce a false record, such as wheat with no grower. So a network estimates both sides of their position.

**Debit** is estimated from the average for their demographic group, calculated without the registered subscribers. The debit of a public figure is estimated from the holdings that are publicly known.

**Credit** is estimated from a production model for their occupation, region and known activity, calculated without the measured producers (§4.4).

> **A non-participant can neither draw on their estimated position nor be charged for it.** The estimate is a statement about material flows in the world. It is not a claim on the person, and the person has no claim from it.

#### Accounted, and realizable

**Accounted** means that a person has an estimated credit and an estimated debit. Every human is accounted. The estimate is a statement about material flows in the world.

**Realizable** means that a position counts toward what the person may consume. That needs two things: the person holds a verified account, and observed, attested records have replaced the estimates.

> **Everyone is accounted. Only subscribers are realizable. Participation is the act of turning an estimate into a record.**

#### One person may hold an account with more than one network

**Those are two subscriptions, not two lives, and they are not fraud.** Each network verified a real human and gave them one account, which is what rule 1 requires.

**The two sets of books are not reconciled and are not added together.** Each network computes that person's position from the evidence it holds, through its own settings.

##### An example, with the numbers

One person works **8 hours** on a Monday, and holds an account with each of two networks.

Network A has a baseline credit of 4 hours a day, so it records 8 + 4 = **12 hours** for that Monday. Network B has a baseline credit of 10 hours a day, so it records 8 + 10 = **18 hours**.

**Both figures are correct.** Each network read the same two physical facts, eight hours worked and one human alive, through its own settings.

> **The two figures cannot be added, and §4.2 says why.** They come from different weighting models, so they are not in the same unit. No account holds 30 hours, and IC-7 was not breached, because IC-7 applies to each account on its own.

**A purchase clears against one set of books only.** If the seller accepts Network A, the consumption gate `D ≤ ρ·(C + P)` is checked against A's figures and the event is recorded in A's log. Network B never sees it. The same purchase may clear on one network and be refused on the other, because the two use different baseline credits and different values of ρ.

**Where a network's records are partial it publishes a coverage figure saying so, and where a subscriber leaves activity undisclosed the network estimates it and errs against them** (§4.4). The gap is measured and declared rather than hidden.

---

<!-- tag: fnd-s4-2 -->
### 4.2 It decides what counts as evidence, and publishes it

> **A trust network publishes, for every kind of work it credits, what evidence that work requires. That published set is its contract with the subscriber. A network should therefore never credit a kind of work it cannot get evidence about.**

**Two things follow.**

1. **A subscriber cannot claim work the network has no rule for.** There is no rule to satisfy, so there is no credit claim to make.
2. **A network that cannot say what would count as evidence does not credit that kind of work, and says so in public.**

**So "credited but measured badly" is not a state this design produces.** A kind of work is either covered by a published rule, in which case the evidence exists and the hours credit in full, or it is not covered, in which case nobody was promised credit for it.

##### An example, with the numbers

A network publishes its rule for translation work: **the translated text exists, and the client confirms receiving it.**

- **A** delivers a translation that took 20 hours, and the client confirms it. The rule is met, and A is credited **20 h**.
- **B** says that they translated for 20 hours. There is no text and no client. The rule is not met, and B is credited **0 h**.

**B is not being judged and B is not being punished.** B knew the rule before starting, because the network published it.

**Now change the network instead of the person.** A network may accept a different record of the client's agreement, such as an order signed before the work began. It writes a rule for that case. Once the rule exists, a translator who holds such an order and the finished text is credited 20 hours. No rule can credit a service that nobody asked for (§4.5, §4.6).

#### What the evidence usually is, by kind of output

**A recorded credit becomes usable when its output is verified, and how an output is verified depends on what kind of output it is.**

| Output | How it is verified |
|---|---|
| **Goods** (matter or energy) | **The hand-off.** The receiver accepts possession, and the debit that rides with it, which attests that the goods exist (§4.5). |
| **A service** (often with no physical output) | **A receiver who asked for it confirms** that it happened. The confirmation is also the consent that puts the hours on that receiver (§4.5). One confirming receiver is enough. |
| **Enrichment** (intangible work, such as teaching, writing or performing) | **Where it is given to other people, a receiver who asked for it confirms**, as for a service. A violinist who plays alone has given no concert. For other enrichment, evidence that the work happened, under the network's published rule. §2.3 gives an example of such a rule, for study. |
| **Self-care** (the work of keeping yourself alive) | **Proof of life.** A verified living human demonstrably maintained itself. This is statistical, and it costs almost nothing to check. **Any contact with the network is proof.** The baseline credit is given at a contact, for every day since the last one: 7 days with no contact at `F` = 10 is 70 hours at the next contact (§2.3). |
| **Essential care** (work that continues another person's life) | **The network's published rule for that kind of care.** The receiver does not have to confirm it. Where the receiver cannot confirm, a second witness does (below). |

**Two rules stop this becoming a route for fraud.**

- **Verification asks whether the work happened, and whether a receiver accepted it. It never asks how much anyone valued it.** For enrichment the temptation is to let credit depend on feedback, such as likes, citations or applause. That is forbidden. Feedback is not credit (§4.6), and letting feedback create credit would make feedback a currency by the back door.
- **Weak evidence weighs near zero until something corroborates it.** An unwitnessed claim of ten hours of thinking is recorded faithfully, because A7 requires everything to be recorded, but it has the weakest basis and the lowest confidence, so a cautious weighting values it near zero. This works inside a rule and never in place of one. A claim matching no published rule is recorded and credits nothing.

#### Essential care is a published list

**Terms used here.** **Essential care** is work that a network counts as continuing another person's life. A parent who feeds and washes an infant gives it. So does a surgeon who operates on an accident victim. **That meaning is a suggestion. Each network writes its own list** (§2.9). A network can put a kind of enrichment on its list, and schooling for young children is a likely entry (§2.3).

> **A network that counts some care as essential publishes the list, and an evidence rule for each entry on it.** The baseline credit is published the same way: named activities, each with its own rule (§5.1).

**The list decides which hours land on nobody.** Essential care is credited to the carer and adds no debit to the person cared for (§4.5). So an entry on the list is credit with no debit beside it.

Where the receiver can confirm the care, the evidence is the receiver's confirmation, as for any service. Where the receiver cannot confirm it, as with an infant or an unconscious patient, the evidence is **a second witness, made on a different path** (§4.3). A hospital's admission record is one. Another carer's record is one.

##### Why each entry needs evidence, with the numbers

**A network with `F` = 10 h/day and ρ = 0.330.** Two adults each claim 14 hours a day of care for the other. IC-7 caps each at 24 credited hours a day.

| | Credit a year | New debit a year | Change in what each may take on |
|---|--:|--:|--:|
| Honest, baseline credit only | 3,650 h | — | — |
| The pair, with the 14 hours on the essential list | 8,760 h | 0 h | 0.330 × 5,110 = **+1,686 h** |
| The pair, with the 14 hours counted as any other service | 8,760 h | 5,110 h | 1,686 − 5,110 = **−3,424 h** |

**In plain words: a false service that lands on the receiver costs the pair 3,424 hours a year each. The same false service on the essential list gains each of them 1,686 hours.** A service that goes on the debit of the receiver has a check built in. Essential care does not, so its check must come from the evidence rule.

**Writing that rule is the network's work** (§4.3). Aequitas adds no rule of its own here.

##### An entry may be one figure for a whole kind of care

**A network may publish one figure for the care of a child, as it publishes one figure for self-care** (§2.3). It does not record how the carer spent those hours. Some go on feeding, some on washing, and some on cooking for the child. The network divides none of them.

**A network may also set the most that one carer can claim.** That limit is the network's own rule (§2.9).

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

**A counterparty re-computes a claim from the shared physical record, through its own weighting model.** It does not import the other network's number.

> **This is comparison, never conversion. Nothing is exchanged between models, and each party re-reads the same physical log through its own weighting.**

**Converting a balance from one model into another would set an exchange rate between two credit-standards.** That is a medium of exchange, and A3 forbids it. It is also why the 12 hours and the 18 hours in §4.1 cannot be added: they are not in the same unit. The rule is conformance requirement 4a.

**A network with lax checking therefore cannot export the credit it issues.** Whoever trades with its members discounts it.

> **Left to each network.** To calculate a claim again, a counterparty must see what it is drawn from, and personal ledgers are private (§4.7). The check on a lax network is as strong as the network's way to prove *"this pledge is drawn from X hours recorded under weighting model M"* without showing the history (OP-22, minimum audit disclosure).

#### What subscribing discloses, and what it does not

> **Whatever a subscriber puts into the accounting is open to the network that keeps it. Whatever they keep out was never in the accounting at all.**

**A trust network cannot check arithmetic it is not allowed to read.** So a claim entered into the books — a credit claim, a hand-off, a figure in the record of a good, a passage claim off a plant's flow sheet — is auditable by the network, and entering it is what makes it so.

**Three things this does not say, and each matters.**

| Not this | Because |
|---|---|
| *"A subscriber discloses everything they do"* | **§4.4 names five legitimate cases of not recording** — subsistence, gifts, barter, output held back for the money economy, and produce listed with two networks. **Produce you do not enter cannot be sold on the network, and that is the only cost** |
| *"Every network runs the same transparency"* | **How much anyone other than the network can see is the network's own dial** (§4.7). A single global setting would be the central authority A8 forbids |
| *"Auditable therefore means checked independently"* | **It does not.** Reading a plant's own flow sheet is still reading the plant's own record |

> **Transparency and independence are different things, and this section supplies only the first.** A record can be completely open and still unable to contradict the fault that made it. A check that compares a thing to itself can find a mistake and cannot find a hole. What defeats a self-serving claim is a record made on a different path — the power bills, the intake weights, the counterparty's own receipt.

#### What a published rule does not do

**This does not make every kind of real work documentable.** Some kinds will not be, and a network that cannot write a rule for one leaves that work uncredited.

**What changes is where the gap sits.** It moves out of a weighting nobody can see, and into a published list anybody can read before joining. A person can tell in advance whether their work counts, and can choose a different network, or none.

**§4.5 states the other half of this:** the accounting covers what is claimed and attested, and everything else is life. That says the system need not capture everything. This says a network must state in advance what it does capture.

**How a network decides which rules to write is its own business.** It may take proposals from its subscribers, from a trade body, or from nobody at all. Aequitas does not say, and cannot (§2.9, A8).

---

<!-- tag: fnd-s4-3 -->
### 4.3 It checks claims, and chooses how hard to check

**§4.2 says what a network accepts as evidence. This says how thoroughly it establishes that the evidence is real.**

**The question a check answers is narrow: did this recorded event actually happen?** It is not a judgement about the person, and it is not an opinion about whether the work was worth doing.

**There are four ways to answer it, and they form a ladder.** A network may sit on any rung, and different parts of one network may sit on different rungs.

| Rung | How an event is established | What it needs | Its weakness |
|---|---|---|---|
| **1 — people vouch** | Humans who were present confirm it, with several signing off | Nothing at all. This works in any village on Earth today. | People can agree to lie together |
| **2 — reputation and stake** | Verifiers stake their standing, and the pattern of attestations is audited across a social graph | A social graph, and auditors who are credited for auditing | The hard rung. It is expected to grow rather than be designed in advance |
| **3 — instruments** | Sensors, and signed tamper-evident records, establish the physical event | Meters, scales, cameras, telemetry | Whoever controls the instrument controls the answer |
| **4 — continuous machine tallying** | Software tallies the whole logistical record without being asked | Far more than exists today | Speculative |

> **Every rung must produce records that every other rung can read, and the system must degrade downward without breaking. A region using instruments and a region using a notebook must be able to trade.**

**Without that rule, well-instrumented regions gain a standing advantage over poorly instrumented ones, and Aequitas reproduces the development gap it exists to remove.**

#### Climbing the ladder makes checking cheaper, not dearer

**A rung has two prices, and they move in opposite directions.** The setup price is the tools bought once, and it rises as you climb. The marginal price is the work each further check takes, and it falls.

**The setup price never lands on the goods.** Tools are paid for when they are bought, and sit on the asset, shared among its holders by how long each one held it (§4.5). A tool's cost is never divided into the things it measured.

**And a check is often not an extra act at all.** For goods the basic check is free, because the hand-off is the check. The receiver, by taking the goods and the debit that rides with them, attests that the goods exist.

##### An example, with the numbers

A farm ships **1,000 sacks** in a season. Each computes to about 10 hours, so the season is about 10,000 hours of grain.

| Rung | What checking costs for the season | Its share of the 10 hours in a sack |
|---|---|---|
| **1 — the receiver signs for what they take** | 0 h, because this is the trade itself | **0%** |
| **2 — the network samples and checks the method** | about 2 h of desk work | **0.02%** |
| **3 — a scale on the loading dock** | about 0.5 h, which is calibration only | **0.005%** |

**Read the last column downward. Checking gets cheaper per unit as you climb.** A network audit is cheaper per sack than a person watching sacks, because it works on totals and cross-checks rather than on individual items. The full table, including rung 4 and the measured cost at which the whole approach would fail, is in [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).

> **A large checking cost is a warning sign, not a design to accommodate.** No honest process spends a large fraction of its output on keeping records about itself. A network seeing such a figure should audit the producer rather than redesign the ladder around them. Worked, with the measured threshold: [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).

**A rung costs a network different hours in different places, so the figure is the network's own and is not fixed here.** What Aequitas requires is that the figure be published beside the rung, as a sampling rate and a periodic cost, and never as a charge per transaction. A network that states its rung without stating its price is asking to be trusted rather than checked.

#### A second record only helps if it can disagree

**Climbing the ladder gets you a second record. That is necessary and it is not sufficient.**

> **A second record needs two properties, and most people ask for only the first.**
>
> **Independence.** The fault that hit the first record did not reach the second, because the two were made on different paths.
> **Expressiveness.** The second record is *able* to hold a value that contradicts the fault.

**A record can be completely independent and still useless.** If it can only ever say the same thing the first record says, it agrees no matter what.

> **Test expressiveness first, and independence second.** The two cost different amounts to establish. Expressiveness is a property of one record on its own — can this instrument ever emit a value that contradicts the first? You answer it by reading the instrument. Independence is a claim about the relationship between two records, and establishing it means tracing how each was made and showing the same fault could not reach both. That is testimony, and it is dear.
>
> **So run the cheap test first, because a record that fails it cannot be rescued by any amount of independence.** The example below fails on expressiveness and never on independence, and that is the ordinary case rather than a special one.

##### An example, with the numbers

An attacker invents **2.0 kg** of a good arriving from nowhere, and 2.0 kg of the same good going to waste. Every mass-balance check adds up to 0.0 kg, and none of them fires, because the lie was built to balance. Adding more independent records never helps here, because each of them balances too.

**Then weigh the actual pile in the actual barn. The records say 2.0 kg and the scale says 0.0 kg, so the check fires.**

> **What defeats a balanced lie is physicality, not independence. Matter does not agree to be counted twice.**

**This is why the outside total used in §4.4 is a physical measurement rather than a second set of books.** The full worked table is in [`../01-wiki/verification-ladder.md`](../01-wiki/verification-ladder.md).

> **What it does not do.** Rung 3 does not remove trust. It moves trust from the ledger to the instrument. An attacker who controls the scale wins completely, and nothing further along the chain can tell. A rival can calibrate a scale again, and cannot calibrate a lie again.

---

<!-- tag: fnd-s4-4 -->
### 4.4 It estimates what it cannot see, and says how much that is

**No network sees everything.** A4 says every cost lands on somebody's books, and A7 says every human is accounted for whether they participate or not. So a network has to put a number on the part of the world it did not observe, and has to say how confident that number is.

#### A record always beats an estimate, and never the other way round

**A figure a network holds is one of two things.** A record comes from an observation or an attestation. An estimate comes from a published method, used where no record exists.

> **A record replaces an estimate. An estimate may never replace a record.**

**Saying a figure is so does not make it a record.** An assertion is not evidence.

**And a person's estimated position only starts acting on what they may consume once two things are true:** they hold a verified account with the network, and observation has replaced the estimate.

#### Records are annotated, never deleted

**A record is never purged and never edited.** A figure later found wrong is contested, by appending a dated and attributed note. A figure with a better replacement is superseded, by adding the better record beside it.

**A falsehood is not prevented at the moment of writing. It is made permanent and traceable, and it is exposed by arithmetic the moment any part of what it describes is measured.** This is how a scientific literature handles a wrong result, and it is the only method that needs no authority standing at the door deciding what may be written down.

##### A network publishes how a correction is asked for

**The two paragraphs above say what happens to a wrong record. They do not say how anybody gets one looked at, and a rule nobody can invoke is not available to them.**

> **A trust network publishes a procedure for correcting records. Aequitas requires the procedure to exist and to be readable before anyone joins. It does not say what the procedure is.**

**Three things it covers, and they are different problems wearing one word.**

| | What it is |
|---|---|
| **A mistake** | The record describes the right event and gets a quantity wrong |
| **Bad data** | The instrument, the method or the source behind the record was faulty |
| **Fraud** | The record describes an event that did not happen |

**Four properties any procedure must have. An implementation must be able to show how it meets each.**

| # | What must hold | Why |
|---|---|---|
| **1** | **The procedure is published, and is readable before a person joins.** | This is §4.2's rule applied to correction: a network that will not say in advance how a record is challenged is asking to be trusted rather than checked. |
| **2** | **It says who may raise a correction, and on what evidence.** | A route only the network can open is not a correction procedure. |
| **3** | **It says what happens to the record while the correction is open.** | A contested record is still being read. **The append-only rules above govern the outcome and say nothing about the interval.** |
| **4** | **Every correction is dated, attributed, and appended.** Nothing is deleted and nothing is edited. | The paragraphs above, stated as an obligation on the procedure rather than on the record. |

**This is §3.7's shape, applied to records rather than to constants.** That section states what a cost-constant audit must achieve and leaves the design to the network. The same division holds here: Aequitas states what must be true, and never how to build it (§2.9).

#### How much of a region's output the books did not see

**A network has to say how much of a region's output is missing from its own records.** That figure is one subtraction.

> **R = N − Y**
>
> **N** is the independently known total for the whole area being described, such as agricultural statistics, trade data, or a satellite survey.
> **Y** is what the measured producers actually recorded.
> **`R` is the leftover. It is computed, published whole, and divided by nothing.**

**Two conditions, and the leftover does not work without both.**

1. **An independently known `N` must exist.** It does for major commodities, and it does not for everything. Where no `N` exists, this form is unavailable rather than weak, and a fabricated `N` is the failure it invites.
2. **`N` and `Y` must measure the same quantity, over the same piece of the world, over the same stretch of time, with error bounds smaller than the difference between them.** Fail any one and the gap between them is an artefact of the mismatch rather than a real leftover.

> **Condition 2 is not a formality. On the project's own worked case, skipping it made the unmeasured pool look three times larger than it was.** The full case is in [`../01-wiki/estimation-engine.md`](../01-wiki/estimation-engine.md). It is conformance requirement 14a.

**The leftover is continuous, not a single event.** As part of an area becomes measured, `Y` rises and `R` shrinks to what remains. The parts must reconcile against the coarser figure they came from. This is also what catches a fabricated total, because a fabricator does not control which part gets measured next.

#### The leftover is never divided by a count of producers

> **`R` is not shared out across the producers a network happens to know are missing. There is no per-head slice, and no network may report one.**

A run put two different worlds in front of one network. Both give that network identical books: the same `N`, the same `Y`, the same count of missing producers, the same `R`. The truth behind them differs by a factor of 1.21, and no rule computed from those numbers can tell the two worlds apart.[^residual-denominator]

**And a head-count is the wrong kind of quantity to divide by.** §2.8 asks whether the thing being divided left a physical trace. A region's unseen output left one — hectares, vessel-days, throughput measured by the same survey that produced `N`. A count of producers left none. Dividing by the count says a 100-hectare farm and a 600-hectare farm each produced the same amount, which no instrument ever said.

#### The estimate for a producer who has not joined

**A7 requires an estimated position for every human.** For a producer outside the books it comes from the production model of §4.1: their occupation, region and known activity, computed while excluding measured producers.

> **The model is computed over the leftover, never over the whole population.**

**Computed over everybody, the rule rewards hiding.** Producers who are better than average install instruments to prove it, and leave the pool. Those who are worse stay unmeasured, and receive an average that their own absence pushed upward. Computed over the leftover, the estimate gets worse for those who remain as the good ones leave.

##### An example, with the numbers

A valley of 100 farms. Eighty subscribe and record 82,000 t between them. A satellite survey puts the valley at 88,000 t. The same survey measured the land of the twenty farms that did not subscribe: 5,000 hectares between them, unevenly held.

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

**A producer can be missing from the books in two ways.**

**Unsubscribed** means that the person holds no account with this network. A farmer who has never joined is unsubscribed.

**Unrecorded** means that the output is not in this network's books. A subscriber's vegetable garden, which a drone survey saw and the ledger did not, is unrecorded.

> **The two are independent. A subscriber can have unrecorded output, and most will.**

**This is §4.5 stated from the other end** — *the accounting covers what is claimed and attested, and everything else is life* — and §3.2's subsistence corollary already works one case of it through: growing food and eating it yourself nets to zero on labour and costs what it consumed.

**Subscribing has a transparency requirement for what moves through the accounting**, so a good that passes through a hand-off has records of where it came from. It does not require a subscriber to record everything they do. §4.2 is why: a network credits no kind of work for which it has published no evidence rule, so there are kinds of activity a subscriber could not record here even if they wanted to.

#### Choosing not to record output is legitimate, and the discipline already exists

**None of the following is evasion, and none of them needs a rule to stop it.**

| The case | What is happening |
|---|---|
| **Subsistence** | A farmer feeds themselves and their farmworkers from part of the harvest, and records none of it (§3.2) |
| **Gifts** | Handing a thing to somebody outside the system is not an event, so no record is made. Giving a thing to somebody inside it, with no hand-off recorded, is the same case. The debit stays with the giver (§2.6, rule 3) |
| **Barter** | No hand-off is recorded on this network, so this network never sees it |
| **Output held back for the money market** | **During adoption this is the common case.** A producer keeps most of their output for the ordinary currency economy and puts a slice on a trust network (§4.8) |
| **The same output offered on two networks** | A producer lists produce with two networks so it has a better chance of finding a buyer. **A transaction lands on exactly one network and the seller picks which** (§4.0, fact 2) |

> **The discipline needs nothing added to it: produce you do not enter into the network cannot be sold on the network.** Withholding output is withholding it from your own buyers, and that is the only cost.

**So a network does not need to capture everything, and should not try.** §4.5 says the same thing about work nobody can observe, and says why attempting it would be *futile and grotesque*. What the network owes is not total capture. It is a statement of how much it did capture, which is the coverage figure below.

**Gathering data on non-participants, and helping a producer bring their supply chain into the record, are both work that a network does for its subscribers.** The workers are credited, and the subscribers take on the hours (§4.7).

#### A figure built from two incomplete readings needs a label, and the label must be earned

**A quantity *counted* over incomplete coverage is a floor.** Under-recording can only understate a count, so better coverage moves the figure in one direction only, which is up.

> **That holds for a count. It does not survive a subtraction.**

**Subtracting an incomplete figure reverses the direction of every error inside it.** So `R = N − Y` is not automatically a floor, and which operand is blind decides which way it is wrong.

##### An example, with the numbers

Published figures: `N` = 88,000 t, `Y` = 82,000 t, so `R` = **6,000 t**.

- **If `Y` under-records by 4,000 t,** the true `Y` is 86,000 t and the true `R` is 2,000 t. Then 6,000 t is a **ceiling**: the published figure is 3 times the truth.
- **If `N` under-observes by 10,000 t,** the true `N` is 98,000 t and the true `R` is 16,000 t. Then 6,000 t is a **floor**.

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

**`N` is a physical total measured outside the ledger and reconciled against the ledger's own sum.** It asserts nothing about anyone's honesty, and anyone holding the same instrument computes the same leftover.

> **Ask this about any check and you will know at once what it can find. Does this check compare two things made on separate paths, or does it compare a thing to itself?**

**A check that compares a thing to itself can find a mistake. It cannot find a hole.** If part of the record was never written, both sides of the check are missing it and both sides still agree. Delete two sacks from both halves of a farm's record and every arithmetic check over that record still balances. Only a record made on a second path — the buyer's own receipt, or a physical total — can see the gap. It is conformance requirement 14b.

**Three kinds of flow, three outside witnesses, and none of them needs an authority.**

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

**A4 assigns a consequence to whoever caused it and to nobody else, and states that where causation is unresolved the consequence is held explicitly unassigned until an attribution witness exists.** The leftover is that case, by name.

**What is and is not a witness:**

| | Is it a witness? |
|---|---|
| **A producer joins**, and their share is traced back from records that already exist | **Yes.** It names a principal |
| **Conservation arithmetic**, `R = N − Y` | **No.** It establishes that activity is missing and never says whose |
| **A heuristic** spreading `R` across the producers a network happens to know about | **No.** Two worlds differing by a factor of 1.21 hand one network identical books |

**In plain words: the leftover is covered and unattributed, which is a state A4 states rather than a gap A4 tolerates.** Assigning it to subscribers who did not cause it would contradict §3.2 and would be collective punishment.

> **What the wording does not do.** It obliges nobody to go looking for the witness. A network that resolved nothing would satisfy A4 forever by holding everything unassigned. The pressure to resolve sits outside the axiom: joining is the only way a dark producer can transact at all (below), and §3.7 names the two parties with a private interest in the audit of extent — the instrumented producer, harmed when undocumented produce prices too cheaply, and the dark producer themselves. A4 states what conformance is. It was never the thing creating the incentive.

**Nothing extra has to be built for the trace back.** Both records already exist for other reasons: the ambient-stock measurement of regional pollution (§3.6), and the independently known total above.

**And the damage is not left out of the reckoning meanwhile.** A pollutant's weight floats with the ambient stock (§3.6), so unmeasured producers' emissions are already in the stock everyone is weighed against. A subscriber pays a rate that reflects the total damage while being charged only for their own units.

**What the gap is instead of a debit: a published coverage figure**, such as *"these books cover 60% of this region's measured output."* A counterparty re-computing under its own model discounts goods from a thinly covered region. Coverage becomes a quality of a network's own output rather than a charge against its members.

> **The coverage figure is `Y ÷ N`, so it has the subtraction problem in its own form.** A blind `Y` understates coverage, so the books are better than they say. A blind `N` overstates it, so the books are worse than they say — and that is the direction which flatters the network. The same three labels apply, and `not identified` is the default. A network publishing a bare percentage with no direction on it is publishing a number nobody can use.

#### When a person joins, their position is reconstructed back to their birth

**Not to the network's founding, and not to the joining date. A whole life.**

> **The reconstruction runs on both sides. The debit and the credit are both rebuilt.**

**Every living human accrues credit for the hours they spend keeping themselves alive** (§2.3), so a lifetime reconstruction brings a lifetime of that credit with it.

##### An example, with the numbers

A median lifestyle commands about **1,380 hours** of other people's labour a year (§3.9). Being alive earns about 3,650 hours a year (§2.3, §5.1).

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

1. **An estimate for an undisclosed period is computed over the undisclosed leftover, not over the whole population.** This is the rule above, applied to periods inside one life. Without it, a person who documents only their flattering years free-rides forever on an average their own silence inflates. Selective disclosure is expected and is not an exploit, provided this holds.
2. **An estimate errs against the estimated party, on both sides.** Debit is estimated at the unfavourable end and credit at the conservative end, so supplying evidence always pays, whichever way the truth lies.

3. **The declared span is a record.** A declared span is how long the person says they have lived, and it decides how many years the reconstruction rebuilds. It is not exempt from the rule at the head of this section: an assertion is not evidence. Where the span is not evidenced, the network sets it by one published rule — back to the earliest date the available evidence permits — and what that rule produces is a record, corrected by supersession and by the procedure above, like every other record. The rule names a date, and not a direction, because the direction changes with the network's settings. Each declared year adds `ρ·F·365` hours to the debit limit and about 1,380 hours of consumption to the debit. Above `ρ·F` = 1,380 ÷ 365 = 3.78 hours a day a longer span helps the person. Below it, a shorter span does: at `F` = 2 and ρ = 1.0 a person may take on 650 hours more for every year of their own life that they leave out.

> **Why the two sides are not treated alike, and it is not a preference.** Over-estimating somebody's debit consumes nothing — it lowers what they may take on by an amount they were not using. Over-estimating their credit lets them take on real consumption on the strength of a guess about production. The two errors are the same shape and have opposite consequences, which is why a position only starts acting on what a person may consume once observation has replaced the estimate (A7).

> **Credit is issuable backwards, and this is where that happens.** When a person joins, their earlier real contributions enter the record at the dates they occurred, not at the date they joined.

> **Subsistence is exempt and must stay exempt.** The baseline credit is not an estimate. It is credit for a lived day, counted at the network's published durations and attested by proof of life (§4.2, §2.8). So condition 2 never reaches subsistence, and a person who cannot document a life is not thereby impoverished by this rule.

**Two rules still hold.** A non-participant is never charged for an estimated position, and nothing is charged until they join, which is voluntary. And §3.6's rule that a revision never invalidates a completed act still holds, because acts before joining were never gated by any network, so no permission is being withdrawn.

> **Left to each network.** A whole-life record is a dossier: birthplace, every residence, employment history, commuting distance, vehicles owned. Disclosure is voluntary, but the incentive runs toward disclosing. So §4.7's split of public market data from private personal ledgers has to hold across a lifetime (OP-22, minimum audit disclosure).

---

<!-- tag: fnd-s4-5 -->
### 4.5 It credits work

> **There is one credit. It is time spent by a person, recorded as material flow. Everyone earns at the same rate, and therefore influences at the same rate.**

**§2.3 defines what a credit is and which activities qualify for one. This section is what a network does with that** — the rate, who takes on the hours of a service, training, durable assets, and work nobody can observe.

**The rate is one hour for one hour, whichever of the three categories an activity falls into.** Production, service and enrichment are three names for how feedback reaches the work, which is §4.6. No rule may use them as an accounting boundary (§2.3).

#### Who takes on the hours of a service

**Terms used here.** A **service** is work done for a receiver: on a thing that they hold, or on their person. An **essential service** is one on the network's published list of work that continues a person's life (§4.2). A receiver **asked for** a service when they consented to it (§2.7).

> **A person takes on a service's hours only when the service is not essential and they asked for it.**

An essential service adds 0 h to the receiver's debit, whether the receiver asked for it or not. Any other service adds the worker's hours to the debit of the receiver who asked for it, and 0 h to a person who did not ask.

**Two rules give the table.**

**1. A person who asks for another person's work takes those hours, and they are that person's debit** (§2.2, §2.7). The debit is created on the receiver, so nothing moves and A3 is not involved. Where the work is on a thing, the hours go into the thing's record, and A5 says that possession decides who has them. A plumber's hours go on the pipes, and later holders share them by holding time (below). Where the work is on the receiver's person, there is no thing to hand on, so all of the hours stay with the receiver. A barber's hours stay with the customer. The receiver takes on the hours of the service and the materials it used up. They do not take on the worker's training, or the tools and buildings that were still there afterwards (below).

**2. Work that continues a person's life adds no debit to that person, whoever's hands do it.** There are two cases, and each has its own reason.

**Where the hands are the person's own,** the work is self-care, which the baseline credit covers. A debit counts only what a person takes from the world or from other people (§2.2). A person's own hours on their own life take nothing from either, and they are in no thing. Self-care at `F` = 10 credits 10 hours a day and adds 0 hours of debit (§2.3).

**Where the hands are another person's,** the work is essential care: a parent feeds an infant, or a surgeon operates on an accident victim. It adds no debit because the network's published list says so, and the list is a choice that the network declares (§2.8, §4.2). Where the receiver could not consent, §2.7 gives the same answer with no list.

**One line separates the work that adds debit from the work that does not: is the work needed to keep the person alive?** It gives the same answer for a person's own hands and for another person's.

**A person's own hands.** Work that is needed to keep them alive is inside the baseline credit, and it adds no debit. Rest and pleasure earn no credit and add no debit (§2.3). Work on a thing that the person holds earns credit, and adds the same hours of debit (§3.2).

**Another person's hands.** The worker is credited in both cases. Work that is needed to keep the receiver alive adds no debit to the receiver. Other work adds its hours to the debit of the receiver who asked for it.

**A paramedic and a cosmetic surgeon show it.** A paramedic who keeps a crash victim alive is credited, and the victim takes on none of those hours. A surgeon who does cosmetic surgery that a customer chose is credited, and the customer takes on all of them. Each network's list says where it draws the line (§4.2).

**A network's list can go further than survival.** A network that counts schooling for young children as essential credits the teacher, and adds no debit to the child for the teacher's hours (§2.3).

**The rule is about hours of work that keep a body alive.** The food a person eats and the medicine they take away are things, and each has its debit as any thing does (§2.6).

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

*(Illustrative digits.)*

**What a carer or a hospital uses up in essential care stays with them.** The supplies used on the unconscious patient were goods the hospital held, and the hospital used them up. They stay with its members, divided by the hours each worked (§3.5). Medicines that a patient takes away are a hand-off like any other (§2.6).

> **Essential care has a material debit of its own, and the person who receives the care does not take it on.** Pledges are what let the carers take it on (§4.6). Care that people do not pledge for is hard to staff.

**Which services are essential, and what counts as asking, is each network's published rule** (§2.9, §4.2).

##### One service, many receivers

**Terms used here.** A **ticket** is a record that one person agreed, before an event, to take a share of what the event will use up. A subscription to a network is a ticket in this sense. So is a city's record of a resident who consented to its services.

> **The receivers of one service take on what the event itself used up, divided among the tickets in equal parts.**

| | The rule | Why |
|---|---|---|
| **What is shared** | The work and the materials that the event itself used up. **The performer's practice, the cleaning done before, and the building are left out** | A cost reaches a unit only if it was used up producing that unit (below) |
| **How it is divided** | In equal parts, one for each ticket | A ticket is a record, and each ticket is one equal part by contract (§2.8). The divisor is tickets. It is never a count of people whom nobody recorded (§4.4) |
| **When the debit lands** | When the work is done. **Buying a ticket adds 0 hours** | The ticket is the consent. The debit is the work (§2.7) |
| **A holder who stays at home** | Carries their share | They consented, and the work was done for them |
| **A cancelled event** | Each ticket has its share of the work already done: ticketing, advertising, cancelling | Only work that was done exists to be shared |
| **A person who hears it with no ticket** | Carries nothing, in a park or outside a festival fence | They agreed to nothing (§2.7) |

**This is the split rule of §3.8.** A thousand seats at one performance are a thousand parts of one thing. It is not joint production, where the outputs differ and nothing is divided.

###### An example, with the numbers

A crew of 20 works 5 hours each on the night, and the concert uses up materials that read 20 hours. **The concert's cost is 20 × 5 + 20 = 120 hours.** *(Illustrative digits.)*

| The case | Total | Tickets | Each ticket has |
|---|--:|--:|--:|
| A full house | 120 h | 1,000 | 120 ÷ 1,000 = **0.12 h** |
| A larger venue, with more ushers | 200 h | 5,000 | 200 ÷ 5,000 = **0.04 h** |
| A low turnout | 120 h | 100 | 120 ÷ 100 = **1.2 h** |
| Cancelled after 10 h of ticketing and advertising | 10 h | 200 | 10 ÷ 200 = **0.05 h** |

**In plain words: the tickets always add up to the cost of the event, and never to more.** A 1-hour lecture to 500 people who asked for it puts 1 ÷ 500 = 0.002 hours on each, and 1 hour in all. One receiver is enough. With one ticket, the whole cost is that person's.

**The size of a share is not known when the ticket is bought.** A low turnout makes each ticket heavier: 1.2 hours against 0.12 hours above. Consent is to the act and not to the figure (§2.7), so the debit lands on the night, including on a holder who is over the consumption gate by then. Whether a ticket states a highest share is the organiser's contract. Whether the consumption gate is also read when the ticket is bought, against an estimate, is the network's rule.

> **An organiser can record practice, cleaning or upkeep as hours of the event.** Its members then move their own operating debit onto the audience. The check is a record made on another path: the dated work records, read against the date of the event (§3.8).

#### Training is paid when it happens, and never charged to anyone later

**A student is credited for their time while training**, under the network's evidence rule for study (§2.3). The debit of training — teachers' time, facilities, materials — is taken on during the training years, cushioned by the backing pledgers grant for it (§4.6). Where a network's list counts the schooling as essential, the teachers' time adds no debit to the student (above).

> **Nothing is charged downstream.** A person who asks for care that their network does not count as essential takes on the doctor's time and the materials the treatment used up (above). The doctor's education is not in that figure. It was underwritten up front, by the people who wanted doctors to exist.

**Pledging supplies the natural limit.** Society decides how many doctors to train by pledging for it. Unpledged study still credits the student's time, because A7 requires real activity to be recorded, but it leaves them holding the debit.

##### The general rule this is the first case of

> **A large up-front cost with a diffuse benefit stays where it is incurred, and cushioned at that time by the backing of the people who pledged for it. It is never charged onward to whoever happens to consume the result.**

**It covers education, media and creative production, research, infrastructure, tooling, and capital.**

**Whether the hours of that work count as credit follows the ordinary rule.** They count when a receiver who asked for the work confirms it, when a receiver takes the goods (§4.6), or when the work meets the network's evidence rule for a kind of enrichment that it has ratified (§2.3). Research that pledges named, that nobody asked to receive, and that no rule of the network covers, earns the backing and no credit.

**Two reasons, and the second is decisive.** Charging a cost onward means choosing a window — how many patients, how many viewers — and every candidate window is arbitrary. And charging onward never terminates: amortise a hospital's construction into each patient's bill and the accounting must then chase the builder's costs, then the equipment maker's, then the steelmaker's, then the doctors' education, back to the first human activity. Carrying the cost where it falls is what makes the arithmetic stop.

**The boundary is capital against consumption, and it is not a question of time.** A cost reaches a unit only if it was consumed producing that unit. The two are told apart by physical fate: did the thing survive the process? A drill bit that survives is capital. The oil it burned is consumption. This is checked against the record of what happened to each thing, never by the producer's own declaration.

> **What it does not do.** A first-time creator attracts no pledges. The path is to make small work with no pledges, gather feedback, and then attract pledges.

#### The making of a durable asset is shared by how long each person held it

**A building, plant or tool holds its creation-cost as debit on the asset itself.** That debit settles in three steps.

1. **Pledges back the holders, so that they may take it on.** A pledge does not reduce the creation-cost. It is permanent backing, drawn from the pledger's finite lifetime pledge budget (§4.6). A facility is built at the scale the community will pledge for, so pledges are both the authorisation and the brake.
2. **The full creation-cost is shared among the asset's holders by how long each held it.** Each holder's permanent share is their holding time divided by the total holding time over the asset's whole life. Pledges cushion the bite; they never shrink the debit, because nothing may vanish (A1).
3. **The baseline credit caps how hard any remainder bites** (§5).

**Why holding time, rather than an equal split.** Holding time is a physical trace, so the split is measured rather than invented. And a new hire bears almost nothing, which removes the entry toll an equal split would impose on exactly the capital-heavy essential work — hospitals, water treatment — that society most needs staffed.

> **A carrier moving goods takes no share of their making.** A haulier holding 1,000 toasters for two days did not make them. Transit adds only the carrier's own transport debit. Without this rule, the supply-chain model of §4.6 would quietly load the making of a toaster onto the truck driver.

##### The rule people attack most, with the numbers

**A barn costs 20,000 hours to build and lasts 20 years. The farm produces 40,000 kg of beef over that life.**

Divided over the beef, the barn would add 20,000 ÷ 40,000 = 0.5 hours to each kilogram. **The record of the beef holds 0.0 hours of the barn.**

**The beef did not build the barn.** Under A1 only people act, so a cost attaches to the people who caused it, and a thing causes nothing. The 20,000 hours sit on the barn's holders.

> **A4 (no externalities) still holds.** Every hour is on a ledger. A4 requires that; it never required the ledger to be the product's (§2.2). Charging a beef buyer for the barn is the same error as charging a ring buyer for the pollution of the mine's fuel, which §3.4 already refuses. One rule, two directions.

**That debit is heavy.** At ρ = 1.2, a debit of 20,000 hours needs 16,667 hours of credit standing behind it, against the roughly 3,650 hours a year a person accrues from staying alive. The barn eats 4.6 years of one person's entire credit accrual, which is why nobody builds a barn they do not need.

**Push it the other way and the cost lands on about 40,000 buyers who did not build it, do not hold it, and never had a say.** The one party who decided is the one party the cost would stop constraining. The full argument, including a harm discovered eight years later, is in [`../01-wiki/property-debit.md`](../01-wiki/property-debit.md).

> **What it does not do.** Two producers of the same good, one with a 20,000-hour barn and one with a 2,000-hour shed, publish the same figure per kilogram. A buyer comparing those figures cannot tell them apart, because a unit's figure answers *"what did this unit consume?"* and never *"what does this producer's whole method cost?"* What disciplines the barn is the builder's own consumption gate, not the label on the beef.

#### Not all work is capturable, and the system does not require it to be

**A1 does not demand total surveillance.** People spend real time editing images and writing captions, and the results travel through conversation and entertainment. Tracing who shared what to whom in order to assign credit is neither possible nor desirable.

> **Much of what people do, they do to entertain themselves and each other. The system does not need to capture it, price it, or credit it, and attempting to would be both futile and grotesque.**

**The accounting covers what is claimed and attested. Everything else is life.** §4.2 states the other half: a network must say in advance what it does cover.

#### Work nobody can observe

**Creative and intellectual work is mostly thinking. It leaves no material trace and has no witness.** Crediting only what can be observed would exclude most of it. Trusting self-report without limit appears to invite unlimited fraud.

**Three mechanisms already close this, and none is new.**

1. **No account may claim more than 24 hours of activity in 24 hours.** The press only runs so fast.
2. **Weak evidence weighs near zero until something corroborates it.** Self-asserted, unwitnessed work has the weakest basis and the lowest confidence, so a cautious weighting values it near zero. This is an incentive rather than an enforcement rule: vagueness is cheap to assert and cheap to hold.
3. **Pledges bound what anyone will underwrite.** Someone generating unwanted volume at scale attracts no pledges, and a pledge is the only thing that moves a claim from asserted to pledged-for.

> **Mechanism 2 works inside a published rule (§4.2).** Cautious weighting decides how much a claim weighs inside a rule the network has already published. It never stands in for a rule that was never written. A network weighting a whole class of real work near zero has written the wrong rule, or has failed to write one.

**Fraud for gain, and fraud for status.** Aequitas removes most of the acquisitive motive for fraud, because there is no wealth to concentrate. It does not remove status-seeking, which is exactly what a false claim of creative hours would be. The defence against that is evidentiary, per the three points above, and not motivational.

---

<!-- tag: fnd-s4-6 -->
### 4.6 It carries what people want made

**Cost says what a thing took. It does not say who wants one.** A network therefore keeps a second kind of record, and it is not credit.

#### Feedback is not credit, and never converts to it

**Feedback is how a society signals what it wants more of.** The in-demand shoe sells out. Someone chooses you as their doctor. People applaud a piece of work. Those already exist today as stock-outs, referrals and reviews.

> **Feedback is non-convertible because it was never credit in the first place. There is nothing to firewall.**

**Not guaranteed.** That feedback cannot be bought. A signal that credit can purchase would be a currency by the back door (OP-6, feedback mechanics).

#### Pledges and signals, told apart by one test

**§2.4 defines a pledge, the pledge budget and backing, and A3 fixes what backing cannot do. This section is what a network does with pledges.**

> **Is it paid for, one hour for one hour, from credit the person already earned?**

| | **A pledge** | **A signal** |
|---|---|---|
| Says | *"I authorise this work"* | *"I want this to exist"* |
| Drawn from | **earned credit, one hour for one hour** | nothing |
| Rate | **A finite lifetime budget, equal to lifetime earned credit, spent once** | Many per hour earned, or unbounded |
| Permanence | **Permanent and non-revocable** | — |
| Looks like | Crowdfunding, commissioning a task, choosing a GP | Likes, ratings, applause |

**A pledge authorises work. It need not involve an object and need not move any debit.** A resident who has earned 4 hours pledges 2 toward mowing the public verge. Someone with a mower sees the pledge, mows for an hour, and submits evidence. The mower receives 1 hour of backing. One pledged hour remains for a later mow. The hour is recorded. It does not count as credit, because no receiver asked for it (below). No object changed hands and no debit moved. The pledge summoned an hour of work, and drew an hour from the pledger's lifetime budget to do it. The underlying credit never moved.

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

**The pledger's budget is spent at pledge time in every one of those rows**, and there is no path that returns it. An undistributed pledge lapses, so a fund that never distributes has spent its pledgers' budgets and backed nobody.

**Where a pledge states no criteria, the backing distributes by hours worked on the work it named.** That is not a preference. A1 rules out the fund itself, because only people act. A2 rules out every basis that weighs one worker's hour above another's — skill, rank, seniority, need. And §4.4's rule against dividing by a head count rules out an equal split, for the same reason: a head count leaves no physical trace. Hours worked is what is left, and §3.5 already divides by it.

**A pledge should say exactly what it is for, as a contribution to a fundraiser does.** The clearest case is a published budget.

###### A pledge to a budget, with the numbers

A company of ten members makes a series. It publishes a budget for a new season: the lights, cameras and sets will add **10,000 hours** of debit, shared equally, so 1,000 hours for each member. Its network's ρ is 0.5. The company asks for 20,000 pledged hours, which is 2,000 for each member, and it publishes one condition: no pledged hour is passed to a member until the pledges cover the whole budget.

| One member, with `C` = 80,000 h | `D` | `C + P` | `D ÷ (C + P)` |
|---|--:|--:|--:|
| Before the new season | 39,500 h | 80,000 h | 0.494 |
| With the equipment, and no pledges | 40,500 h | 80,000 h | **0.506**, over ρ |
| With the equipment, and 2,000 h pledged to her | 40,500 h | 82,000 h | **0.494** |

**In plain words: the people who want the season take on its equipment, and the ten members do not take it on alone.** No record is erased. The 1,000 hours stay in the member's `D`, and the pledged hours stand on the other side of the ratio. At ρ = 0.5 it takes 2 pledged hours to balance 1 hour of debit.

**Until the pledges reach 20,000 hours they are uncommitted and back nobody.** If they never reach it, they lapse, as the table above says of any pledge that is not distributed.

**Criteria may be any conditional thing, including a judging panel.** A prize for solving a hard problem is exactly this: many people pledge toward a stated achievement, a panel decides who reached it, and the backing commits to them. No objective rule stated in advance could replace the panel, because nobody can write criteria for *"solved a problem nobody has solved."*

> **The one condition: criteria are published before the pledge is made.** §4.2 already requires a network to publish its evidence rules before anyone joins, and A8 already requires it to publish what it runs. A pledger choosing a fund is choosing a published rule, and a fund that changes its criteria after collecting pledges is visible on a public pledge ledger (§4.7).

**Not guaranteed.** That power stays spread out. A very large fund with discretionary published criteria is a coordinator with real power over who may consume (P4, coordinator class).

##### A pledge is an act, and it requires consent

**Nobody pledges by default and nobody pledges automatically.** A budget accrues to every living person from birth, because staying alive is credited work (§4.5). Somebody who cannot consent cannot spend any of it, and an infant is the clear case.

**Who can consent, and to what, is the network's decision** (§2.9).

**Why exactly one for one.** Pledges are permanent backing granted to other people. Let the total exceed the pledger's own earned credit and you get more permanent backing across the network than anybody's credit can stand behind. That is a solvency constraint rather than a preference. It is also the only stable value: above one, pledging power grows until pledges filter nothing; below one, the directed economy shrinks to zero.

**And that one-for-one rule is what bounds the backing in the whole system.** Committed backing across a network can never exceed the credit its subscribers earned, so what all its subscribers may take on together reaches at most `2·ρ·C_total` and never more. The factor is 2 at every value of ρ. A network must therefore choose ρ knowing pledges can double its consumption gate (§5.3). What that does to an economy, and why it cannot produce a price spiral, is worked in full in [`../02-research/Problem_pledge-inflation.md`](../02-research/Problem_pledge-inflation.md) — the short form is that inflation needs a seller who raises the number, and A5 leaves no price to raise.

**Because the budget is spent once and never refunded, pledging is a real sacrifice.** Someone pumping influence can no longer pledge for free, and farming a task requires real verified colluders each burning their own finite budget, visible on a public pledge ledger.

> **A budget cannot be manufactured.** It equals credit the pledger earned, and IC-7 caps an account at 24 hours of activity in 24 hours. To back somebody with a million hours you need real, verified humans who each lived a life. So concentration of backing is bounded by the population and nothing else, which §5.5 states.

**Pledges are also where growth comes from.** Where things are sold at a profit, a new thing gets made when somebody expects to sell it for more than it cost. Here nothing is sold for more than it cost (A5), so that push does not exist. The push comes from pledges. Each hour of credit does two things for a person: it balances ρ hours of debit (§2.5), and it gives them one hour to pledge toward something they want to exist.

**Why signals should be plentiful.** Under one-for-one you can only signal for as much as you personally worked, so you signal your top priorities and the system learns nothing about your second tier. Cheap, abundant signals reveal the whole ordering rather than only its top slice.

**Pledging is messy.** There will be unfulfilled pledges, frivolous pledges, and people learning to pledge well. Coordination groups will form around it. A lever people organise around is a lever that works.

#### Everyone alive holds some of this, simply by being alive

**Self-care is credit in full, so like all credit it generates pledging power.** Every living human therefore directs some share of what society works on next. Because the baseline credit is the same for everyone, the spread of pledge budgets per day lived is bounded at `24 ÷ F` (§5.5). That bound is on pledge budgets. It is not a bound on consumption, which §5.5 says nothing here limits, and §5.5 also says how much of a budget on baseline credit alone is left to direct once a person has backed their own needs.

##### A standing pledge

> **A subscriber may make a standing pledge: one act that commits a stated share of their pledge budget, as it accrues, to published criteria.** It needs the subscriber's consent. A network may offer it, and may not apply it by default.

A standing pledge to a sector backs nobody until its criteria name a person. At `F` = 10, a person who accepts a standing pledge of 50% of the budget from their self-care, at age 20, commits 50% × 3,650 × 60 = **109,500 h** by age 80, and keeps 182,500 h to direct.

**Not guaranteed.** A network that offers one standing pledge to every subscriber writes the criteria for a large share of its subscribers' pledge budgets (P4, coordinator class).

#### Recording is never gated. Verification decides when credit counts

**The work is always recorded.** An event is logged the moment work is done, so nothing is left with no origin. What a pledge buys is authorisation and backing, not permission to record.

**But a recorded credit only begins counting toward a person's position when the output is verified** (§4.2). This is verification, not approval. No committee judges the work worthy. The trigger is objective evidence that the output exists.

##### For goods, the hand-off is the verification

**When goods change hands, three things happen at once.** The receiver's acceptance attests the goods are real, which makes the previous holder's credit count. The material debit follows possession to the receiver. And the receiver's own labour, such as transport, is added and will count when they hand the goods on.

**Two consequences.**

- **No downstream buyer can hold a maker's credit hostage**, because credit counts at the first hand-off to any receiver. And because debit follows possession, a would-be gatekeeper's leverage inverts: holding goods means holding their debit, so it is motivated to pass them on.
- **The count checks itself.** A receiver takes on the debit of exactly what they accept, so they will never sign for units that do not exist. The party harmed by an error is the one who catches it, and no dedicated auditor is needed.

**Who has the risk that goods do not sell.** Unsold goods are unrealised credit plus inventory debit on whoever holds them. In speculative production the producer holds them, and the risk falls on everyone who worked the run, shared by hours worked and never dumped by rank. In pledged production the pledges are permanent backing that can be relied on, which removes withdrawal risk but not demand risk — taking the finished good is always a separate act.

##### For a service, the receiver's confirmation is the verification

**A service that is not essential counts as credit only when a receiver who asked for it confirms it** (§4.2). The confirmation does two jobs. It attests that the work happened, and it is the consent that puts the hours on the receiver (§4.5). No credit moves and nothing is added to the cost, so this is not a wage (A3, A5).

| Work | It counts as credit when |
|---|---|
| Goods | A receiver accepts the hand-off (above) |
| A service that is not essential | A receiver who asked for it confirms it |
| Essential care, and self-care | The network's evidence rule is met. No receiver has to consent (§4.2) |
| Enrichment that the network has ratified, such as study | The network's evidence rule for that kind is met (§2.3, §4.2) |

**A service that nobody received is like a loaf that nobody took.** The hour is recorded, because recording is never gated. It does not count as credit. A violinist who plays alone cannot claim to have given a concert. A band that plays in a park, with no consumption gate and no tickets, has no receiver either, so its hours do not count as credit.

> **A pair can fake a service.** A friend confirms 8 hours a day of concerts that never happened. The player gains 8 hours of credit, and the friend gains 8 hours of debit. The 8 hours are also 8 hours of pledge budget. The player may pledge them to themself, which adds 8 hours of backing, so the player's debit limit rises by 2 × ρ × 8 hours. At ρ = 0.330, what the pair may take on together changes by 2 × 0.330 × 8 − 8 = −2.72 hours a day. At ρ = 1.2 it changes by 2 × 1.2 × 8 − 8 = +11.2 hours a day. **The pair gain where ρ is above 0.5.** With no pledge the two figures are −5.36 and +1.6 hours a day. This is the wash trade registered as OP-1 (service → influence). IC-7 caps it at 24 hours a day. Where the network finds the fake, it supersedes the credit, and the backing that was drawn from it (§4.7).

##### Pledged work with no receiver earns the backing, and does not count as credit

> **Work that a pledge named, and that nobody asked to receive, earns the pledge as backing. The same work done for people who consented to it counts as credit, and they share its hours.**

###### An example, with the numbers

One person mows public verges for **1,000 hours** in a year, in a network with `F` = 10, which is 3,650 hours of baseline credit a year.

- **Residents pledged for the mowing, and nobody asked to receive it.** The mower's credit for that year is 3,650 h. Their backing rises by 1,000 h. Their pledge budget rises by 3,650 h. The 1,000 hours are on nobody's debit.
- **The mower works for a city, and 10,000 residents consented to its services.** The mower's credit for that year is 4,650 h. Their backing rises by 0 h. Their pledge budget rises by 4,650 h. The debit of each resident rises by 1,000 ÷ 10,000 = **0.1 h**.

**In plain words: both mowers may consume about the same, because the consumption gate reads `C + P`. Only the city's mower gains pledge budget, which is the say over what gets made** (§5.5).

**What counts as consent to a city's services is the rule of the network and the municipality** (§2.9, §6.4). *"Living in the area for more than a year"* is one such rule, and §2.7 says what kind of rule that is. A person who benefits without consenting takes on nothing. A visitor walks on the clean street and shares none of its hours.

**A service on a network's essential list needs no receiver's consent.** A network whose list has the fire service credits the firefighters and adds no debit to anybody (§4.5).

**A free performance has no receiver.** Its performers and crew may still receive backing from a fund that people pledged to for free public performances, on the conditions that the fund published.

> **Two costs of this rule.**
>
> **Work on things held in common earns less say.** Over 40 years at 1,000 hours a year, the pledged mower has 40 × 1,000 = 40,000 hours less pledge budget than the city's mower. Whoever can gather consent, such as a city, turns work into a say. That is P4 (coordinator class), in one more place.
>
> **A pledge makes no new pledge budget.** The total budget in a network grows only through work that a receiver accepted, through essential care, through enrichment that the network has ratified, and through the baseline credit.

#### When a task attracts more pledges than it costs

**The surplus is backing like any other, and it commits to whoever the criteria name.** Where the criteria are silent it commits to the doers, by hours worked on that task. So people can pledge more for work that is dangerous or dull, and the backing goes to whoever does it. An hour that counts as credit still counts as one hour (A2).

#### What pledges do not decide

**What it does not do.** Pledges say how many of a thing get made. They do not say who gets the last one. That is decided where the thing is handed over, by a queue, a lottery, or pledge-priority (§5).

**Not guaranteed.** That pledges do not follow the people who are already known. Every pledge costs a real person a real hour from a finite pledge budget, and nothing else limits it (OP-6, feedback mechanics).

**Not guaranteed.** That enough people pledge for work that is unpleasant (OP-16, onerousness gap).

---

<!-- tag: fnd-s4-7 -->
### 4.7 It publishes its own workings, and settles disputes

**A network asks people to rely on its arithmetic. What it owes in return is that anybody can re-run it.**

#### The market is public. Persons are private

> **Transparency here is split by level. Pledges, production quantities, hand-offs and the figures in the records of things are public. Individual people's positions are private.**

**A pledger may be anonymous, in the way a crowdfunding backer is, but the pledge itself is visible.**

**That split does real work rather than being a compromise.** Public market data is what makes independent auditing possible at all: a worker can read how wanted their product is, an auditor can watch a supply chain, and nobody can privately mislabel pledged work as speculative when the pledge ledger is public.

**This is roughly where society already sits.** People transfer money today knowing their counterparty and nothing about third parties' accounts, and nobody audits those accounts because that trust is handed to banks. Aequitas does not need more visibility than that. It needs the same visibility with the trust moved.

**And it does not replace existing recourse.** Courts, small claims, contract law and ordinary social pressure continue to exist and continue to handle fraud between people.

> **The narrow question this leaves is OP-22, and it is unsolved.** The bank analogy has one gap: there is no bank to hand validation to. An auditor must be able to see *something*. So the live question is not *"surveillance or privacy"* but "what is the least an auditor must see to check a claim without seeing a history?" Proofs that reveal nothing but the answer are the right shape. The precise set of what must be disclosed does not exist yet, and public pseudonymous events can be analysed to identify a person, which is the classic ledger-privacy problem.

#### How private, exactly, is the network's own choice

**The network does the tallying, so it is the party holding what is private, and therefore the party that decides how privacy works.**

> **Each trust network sets its own privacy practice. Aequitas states the principles and does not dictate the implementation.**

**A network may run something like a card scheme, where neither party learns the other's details and the intermediary knows both sides.** It may instead run complete transparency, with no personal privacy at all. Nothing in the axioms forbids either, and some communities will want the second.

**This is the same kind of dial as ρ and the baseline credit.** Aequitas uses those values and never sets them. A single global privacy setting would be exactly the central authority A8 forbids.

**And opacity is discounted rather than forbidden.** A counterparty re-computes a claim through its own model and discounts what it cannot check, so a network choosing heavy opacity finds its members' claims trade at a discount elsewhere. A network's privacy level becomes a property of its output rather than a rule anyone enforces.

**Not guaranteed.** That the network does not become the party that holds the most information. Whoever tallies, holds, and a subscriber who leaves a network leaves their life history with it. A network's privacy practice also binds people who did not choose it, such as children born into it ([privacy is a network choice](../01-wiki/privacy-is-a-network-choice.md)).

#### What a network owes

**Tallying is a computation, not a judgement made case by case.** The estimate for an unmeasured producer, the leftover arithmetic, the cohort model — these are algorithms.

**That matters more than it sounds, because it makes *"cite your method"* enforceable.** Against a human process that is an aspiration. Against a published algorithm it is a version number, and anyone can re-run it on the same inputs and get the same answer.

> **To be trustworthy a network publishes every estimating number it uses, every method, and anonymised data covering all of its participants. A network that will not show its arithmetic is asking to be trusted rather than checked, which is the thing this system exists to stop needing.**

**How much to reveal about institutions, co-operatives and individual businesses is the network's own call**, balancing the confidence transparency earns against the privacy its members want.

> **And this cuts against itself.** Anonymised participant data becomes more re-identifiable the more of it there is. Publishing more to earn trust also publishes more to identify people by. A network is choosing on that axis whether it means to or not.

##### "Funding" is not a budget. It is recognition

**There is no treasury, no allocation and no grant.** Asking who *funds* an auditor imports a question from money that does not survive translation.

> **Funding, in Aequitas, is the recognition of an activity as creditable, by the people who asked for it.**

**Audit work is work.** It is recorded when it happens, and recording is never gated on approval.

**A network's own work is a service to its subscribers.** Each subscriber asked for it by subscribing, and the subscription record is the consent (§2.7). So the network's workers are credited, and the hours are divided among the subscribers in equal parts, one for each subscription. This is the ticket rule of §4.5, and it is the form a city has with its residents (§4.6, §6.4).

###### An example, with the numbers

A network has **1,000,000 subscribers**. Its 500 workers each work 2,000 hours in a year on audits, estimates, corrections and helping people join. *(Illustrative digits.)*

| | |
|---|--:|
| The network's work that year | 500 × 2,000 = **1,000,000 h** |
| Each worker is credited | **2,000 h** |
| Each subscriber takes on | 1,000,000 ÷ 1,000,000 = **1 h** |

**In plain words: a subscriber takes on about 1 hour a year for the keeping of the books.** The size of that share is not known on the day a person subscribes. Consent is to the act and not to the figure (§2.7).

**The tools and buildings the network holds stay with its workers**, shared by holding time (§4.5). The pollution from what its workers use up stays with them too (§3.4, line 1).

**What *is* scarce is demand and verification.** A pledge says someone wants a piece of work done, and verification decides when the credit counts (§4.6).

##### A network's own founding

**A network is created before its accounting exists. Whether its founders take credit for creating it is the network's own decision.** The founding is recorded as any thing that existed before the ledger is recorded: an estimated entry, made after the fact, that a better record can supersede. Founding credit is at most the hours on the calendar multiplied by the number of founders. It is public, so another network can calculate it again.

#### How a dispute resolves

**A dispute is resolved as a dispute in science is: by replication, by published method, and by dated records.** Both claims stay in the record, and nothing is withdrawn.

##### An accounting system cannot leave every dispute open

**Science can afford an unresolved dispute. An accounting system often cannot.** A field can stay divided for thirty years and lose nothing. But a purchase either clears or it does not, now.

**Sorting disputes apart removes three of the four kinds.**

| A dispute about | How it resolves | Needs a verdict? |
|---|---|---|
| **The physical record** — did 70 g of wheat actually move? | **Arithmetic.** The integrity checks recompute it. **This is not a dispute; it is an error, and recomputation says whose.** | No |
| **The weighting model** — what does a tonne of CO₂ cost? | **Nobody has to accept anyone else's model.** Each party re-computes the shared physical record through its own weights and decides for itself (§4.2). | **No** |
| **An estimate for something unmeasured** | Published method, and anyone can re-run it. The figure has its interval and its label, and better evidence supersedes it (§4.4). | No |
| **Fraud** — someone recorded events that never happened | **A finding of fact, made by the network.** Its own research supersedes the false records, through the correction procedure it publishes (§4.4). The finding is itself a dated record, and it can be challenged through the same procedure. | **Yes** |

> **A transaction never waits on a shared verdict.** Each side computes its own answer over the same physical record and decides whether to trade. Disagreement about weights does not block commerce. It means two parties read the same thing differently, which is a fact about models rather than a deadlock.

##### What correction looks like — nothing is reversed

> **The network supersedes the false credit records with its own research. No past transaction is reversed.** Superseding adds the better record beside the old one, and nothing is deleted (§4.4). It is the same act as superseding any weakly evidenced record with a better one.

**Reversal would be wrong rather than merely difficult.** The goods moved, and you cannot un-eat a sandwich. The counterparty acted on the record as it then stood and was credited for work that really happened. Unwinding the buyer's fraud would corrupt the seller's books to punish someone else's lie.

**Five rules govern what happens.**

| | The rule | Where it comes from |
|---|---|---|
| **1** | **The network supersedes the false credit records with its own research.** How it ranks evidence is its own published choice | §4.2, §4.4 |
| **2** | **Finding the fraud is the network's ordinary work.** The people who do it are credited for their hours whether or not fraud is found. The network's subscribers take on those hours, as they take on the rest of the network's work (above) | §4.3, §4.5 |
| **3** | **Correcting what the fraud caused is debit on the person who committed it.** Where a legal system that keeps its books in Aequitas spends time and materials on the case, those may land on them too | A4: a consequence is assigned to whoever caused it |
| **4** | **A thing handed on during its working life keeps the seller's holding-time share of its creation cost.** Only the material leaves with it | §3.2, §4.5 |
| **5** | **Backing that was drawn from the false credit falls with it.** A pledge is drawn in proportion from the credit that the pledger had not yet pledged. So each pledge falls by the share that it drew from the false credit, and the backing of the person it named falls by the same hours. This holds for a pledge to oneself and for a pledge to another person | §2.4 |

**So `C` falls and `D` does not**, because they really did take the things. If `D` is now above `ρ·(C + P)`, discretionary purchases stop. Handing on some of what they hold is how they get back within the consumption gate, and who takes it does not matter. After a small fraud that leaves them within the consumption gate, nothing need be sold. Essentials stay within reach throughout (§5.4).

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

- **Consumption debit cannot be sold off.** If what they took was eaten, burned or emitted, selling does not help. They cannot trade their way out.
- **There is no bankruptcy, because there is no creditor.** A debit is not a bill and nobody collects it (§2.2), so there is nothing to discharge (§3.9).
- **Backing is corrected too (rule 5).** What a person took on before the finding stands, because the consumption gate is checked at the moment of a transaction (§3.6).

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

---

<!-- tag: fnd-s4-8 -->
### 4.8 It takes people in, it merges with other networks, and it can end

#### Joining replaces an assigned average with your real record

**Two forces make joining rational.** Most people's true footprint is below their cohort average, and their estimated credit does nothing until they join.

**The pitch is: here is what you have contributed, here is what it cost, join and make it yours.** Whether the reconstruction is a windfall for a median person depends on `F`, on ρ, and on how much of their childhood was given to them. At the US method, with every year of childhood counted on the joiner, it is a windfall only above break-even, and the measured rationing band lies below it. With nothing before age 18 counted on them, the median joiner at forty is inside the consumption gate at the edge at `F` = 10 (§4.4).

**The cost of joining is administrative labour, not a penalty.** A producer without instruments genuinely needs more human hours to produce the same verified record, and those hours are a real material cost rather than a thumb on the scale. The incentive to instrument is the ordinary incentive to reduce a real cost.

> **Not guaranteed.** That fixed joining costs do not favour large producers. The work of documentation is heavier for a small producer. Helping a person to join is credited work, and the network's subscribers take on its hours, not the entrant (§4.7).

#### There is entry, and there is no exit

**Entry is joining. There is no matching act on the way out.**

> **Once records of a person exist they are never destroyed. They are only added to, including after that person's death.**

**Two things are easy to confuse.** Ceasing to participate — stop transacting, stop holding an account, live in the gift economy — is always available, and nobody is enclosed. Erasure — removing the record that you existed and what you did — is never available.

**And erasure was never available even before you joined**, because participation is voluntary while coverage is not (§4.1). There is no state of not-being-in-the-books to return to.

**Permanence is a requirement rather than a policy.** Re-weighting recalculates every affected ledger when the science improves, and joining reconstructs a life back to birth. Neither is possible over records that were deleted. A log that can be truncated is not a log.

**On death, a person's record closes but persists.** It stays re-weighable, because the figure describes what happened and what happened has not changed. Credit does not transfer, and nothing is inherited on the credit side. Material debit transfers with the things, as in any hand-off. Consumption and pollution debit does not move. That is not a punishment reaching past death. It is the record continuing to say who did what.

> **One consequence follows from all of this. Because deletion is unavailable, publicity is the only privacy control that exists** (§4.7). There is no falling back on erasure, so §4.7 has more to do. The full note, including the erasure-law reading, is in [`../01-wiki/permanence-and-death.md`](../01-wiki/permanence-and-death.md).

#### Networks federate by agreeing methods, not answers

**Two networks do not negotiate a person's balance.**

> **Merging means agreeing every rule — the baseline credit, ρ, the weighting model, and how a human is identified — after which the merged network computes one answer from one log. Until they agree, each keeps its own book and neither is wrong.**

**So two networks that cannot confirm that two pseudonymous accounts belong to one person cannot merge.** A network requiring a face scan, a fingerprint and a voice check cannot merge with one requiring only a card scan. Proving one human holds one account across two registries is a precondition of merging, not an open problem in the accounting.

**A merge is an ordinary recalculation.** When two networks federate and a person's two accounts become one, the adjustment is exactly as ordinary as the adjustment made whenever new data arrives. Positions are computed from the log and never stored, so there is nothing to migrate and no new machinery to build.

> **The expected trajectory is convergence.** Networks that federate are expected to keep federating and to merge over time, rather than settling into permanently separate regional systems. What that buys: one ledger per person, no coverage gaps at the seams, and no arbitrage between incompatible standards.

**Trust networks are laboratories rather than banks. Their goal is truth and their motive is agreement rather than competition.** A network whose methods let fraud through is helped by another network sharing the methods that catch it. This does not rest on anyone being virtuous: two networks often draw on the same outside evidence, so a bad method in one corrupts the books of the other.

#### Trading across the money boundary

**Aequitas has to be usable by someone who still uses money.** Every participant, for years, will have most of their counterparties outside. A design that only works once everyone is inside cannot get anyone inside.

**Both directions are permitted and both are dearer than trading inside.**

**Selling into Aequitas a good that was made with inputs bought for money.** The good has no record until it is sold in, because its inputs passed through no hand-off here. At that hand-off the maker records its origins, or applies a published template that assigns a figure at once. The maker spent money to make the good, and receives no money for it.

**Selling out of Aequitas, for money.** It is permitted. The debit stays with the seller, because no participant took the goods on. To the network the seller made a gift, and the network records nothing about the money.

**Money is invisible because it is not physical.** A1 says that paper claims never appear on any ledger, so a payment in money is not an event. The goods moved and the ledger records that. No cross-boundary rule exists or is needed.

**The only new object is a template**, which is a cached estimate for a class of good, published with its method and its vintage. It must err against the seller, or recording properly never pays and the template becomes the preferred route.

> **Goods cross the boundary. Standing does not.** Follow a wealthy person paying a hundred workers in money and selling the goods into Aequitas. The workers are credited their own hours, because credit records who was responsible. The financier worked none of those hours and is credited nothing. There is no channel from money to credit, at any scale. You cannot buy hours.

**And extraction exhausts itself.** Buying inside takes on the debit; selling outside never discharges it. So debit grows with every unit extracted while credit grows only with the extractor's own hours, capped at 24 a day. Their own consumption gate shuts them out, and it shuts faster the harder they pull.

**The same holds for an organisation**, because an organisation's debit is at all times its members' debit, divided by hours worked. Closing it and opening another moves nothing. Full paper: [`OP-27_parallel_implementation.md`](open-problems/OP-27_parallel_implementation.md).

> **Left to each network.** To find whether a person hides behind a fake or borrowed membership list — claiming hours for people who did not work them, or leaving their own name off. That is a verification question rather than an accounting one. The accounting has no hole here; the identity layer still has to do its job.

---

<!-- tag: fnd-s5-5 -->
## 5. Settings: the baseline credit, the debit tolerance and the disparity ceiling

### 5.1 What the baseline credit is

**Terms used in this section.**

| Term | What it means |
|---|---|
| **The baseline credit**, written `F` | The hours a day a trust network counts as the work of keeping a human being alive. |
| **Trust network** | The organisation that keeps the books and sets `F` for its own subscribers (§4.0). |
| **ρ** ("rho") | The network's debit tolerance. The multiplier in the consumption gate `D ≤ ρ·(C + P)` (§2.5). |
| **`C`** | A person's cumulative credit — the hours of their life the books have recorded as work. |
| **`D`** | A person's cumulative debit — the material and energy the books have recorded against them. |

> **The baseline credit is credit for time a person spends on the activities their trust network counts as essential to staying alive.**

Those activities are **sleeping, eating, defecating, and keeping oneself clean.** A network may count more, or fewer, or hold them to shorter durations. The list and the hours are the network's to set, and networks will differ.

**The baseline credit is one figure for all of them.** A network does not record which of them a person did on a day, or for how long. Cooking for oneself is inside the row for eating and preparing food in the table below (§2.3).

**That is why baseline credits differ, and the differences are not arbitrary.** One network counts eight hours of sleep and lands near 10 h/day. Another accepts the argument that four hours of sleep suffices and lands near 6 h/day. A third counts sleep alone and lands near 8 h/day. A fourth counts only the hours a body cannot avoid and lands near 2 h/day.

**This is partly a question of opinion and partly a question of fact.** People disagree about how much sleep a human needs. They are also disagreeing about a number that decides whether the network's economy is stable — see §5.3.

#### The evidence on sleep, and how a baseline credit is built from it

**The sleep hours are the largest part of any baseline credit, and there is published evidence for them.** The American Academy of Sleep Medicine and the Sleep Research Society state that adults aged 18 to 60 should sleep 7 or more hours a night, that 6 hours or fewer is inadequate to sustain health and safety, and that whether more than 9 hours carries a risk is not settled ([AASM/SRS consensus statement, 2015](https://aasm.org/aasm-and-srs-publish-new-sleep-duration-consensus-statement/); [full statement, PDF](https://aasm.org/resources/pdf/pressroom/adult-sleep-duration-consensus.pdf)).

**A network is not obliged to use that figure, and Aequitas does not impose it.** What the evidence does is put a network's choice in public where it can be argued with.

#### A worked baseline credit, with the numbers

| Activity | Hours a day | What it is (§2.3) |
|---|---|---|
| Sleep | **8.0** | Self-continuance. **This network recognises it**, and the hours credit like any other recognised hours |
| Eating and preparing food | **1.0** | Self-continuance |
| Washing and grooming | **0.5** | Self-continuance |
| Using a toilet, dressing, other bodily upkeep | **0.5** | Self-continuance |
| **`F`** | **10.0 h/day** | = **3,650 hours a year** |

**That is the value used throughout §5**, and it is one defensible setting rather than the right one. A network taking the low end of the sleep evidence lands at `F` = 9 h/day and 3,285 hours a year. A network counting only sleep lands at 8 h/day and 2,920 hours. Each is a published choice, and §5.3 gives the band inside which any of them works.

---

### 5.2 The baseline credit follows from the axioms. It is not an allowance

**The baseline credit is not a grant, a payment, a benefit, or an income.** Nothing is issued to anybody. It is the ordinary result of A1 and A2, and §2.3 gives the six steps.

> **A person who does nothing else is still doing that work, and the books record it because it happened.**

**What the books observe is that the person lived the day. How many hours that day counts for is the network's published list, which is a declared convention (§2.8).** At `F` = 10 a person who sleeps 6 hours and a person who sleeps 9 are each credited 10 hours for that day.

**The credit has no debit beside it.** A debit counts only what a person takes from the world or from other people (§2.2). What a person eats in the day is debit. The hours of the day are their own, and they are in no thing.

**The alternative would break A2.** Handing a person credit they did not earn would be credit for no time worked. That is exactly the "abstract, issued quantity" A1 forbids, and it is why the baseline credit could never have been written as an allowance.

**The praxis varies. The derivation does not.** A network chooses which activities it recognises and how many hours each takes. What no network chooses is the rule underneath: time spent on work a network recognises credits at one hour for one hour, because A2 already decided that.

---

### 5.3 The value of the baseline credit is an economic setting, with a bound at each end

**Setting `F` is not an act of generosity.** It is the network deciding how much debit the act of being alive balances, and the number has to work.

> **Set it too low and people cannot afford what they need. Set it too high and the books stop rationing anything. Finding the value that balances the economy is the network's job.**

#### The lower bound, with the numbers

**A year of essentials commands some quantity of other people's labour.** Call it `E`. The baseline credit must be large enough that a person doing nothing else can still take that much.

`ρ · F · 365 ≥ E`

**Which goods count as essentials is each network's choice.** Measured for one US person:[^essentials-basket]

- **The narrow basket** is food eaten at home, clothing, shelter, utilities and care. `E` is 516 to 655 h a year. At ρ = 1.2 the lowest baseline credit that covers it is 1.2 to 1.5 h a day.
- **The broad basket** adds household goods, local transport, telecoms and schooling. `E` is 826 to 965 h a year, and the lowest baseline credit that covers it is 1.9 to 2.2 h a day.

**Each range runs from care at the level of countries that cover everyone to care at the US level.**

**Worked, with the broad basket at 965 h:** the lowest baseline credit is 965 ÷ (1.2 × 365) = 2.2 h/day. At `F` = 1 h/day the baseline credit balances 1.2 × 1 × 365 = 438 h of debit, which is 527 h short. A network at `F` = 1 h/day has subscribers who cannot afford to eat. That network fails.

#### What the essential list does to `E`

**The figures above count every hour behind a basket, for goods and for services alike.** An essential service adds no debit to the person who receives it (§4.5). So the part of `E` that a baseline credit has to cover depends on the network's essential list (§4.2). The table is arithmetic on the same measurement, at the US level of care. It is not a new run.

| The network's essential list | Narrow basket | Broad basket | Lowest baseline credit for the broad basket at ρ = 1.2 |
|---|--:|--:|--:|
| No service is on it, as above | 625 – 655 h | 935 – 965 h | 965 ÷ 438 = **2.2 h/day** |
| Care and schooling | 372 – 402 h | 595 – 625 h | 625 ÷ 438 = **1.4 h/day** |
| Every service in the basket: care, schooling, land transport, post and telecoms | 372 – 402 h | 523 – 553 h | 553 ÷ 438 = **1.3 h/day** |

**Worked, for the broad basket at 965 h.** Care is 253 h, schooling 87 h, land transport services 59 h, and post and telecoms 13 h. Together they are 412 h, which is 412 ÷ 965 = 43% of the basket. With all four on the list, a baseline credit has to cover 965 − 412 = 553 h. Food, clothes, housing, utilities and medicines are goods, and a person takes them on whatever the list says.

#### The upper bound, with the numbers

**Compare what the baseline credit balances against what a year of ordinary life actually commands.** A median lifestyle commands about 1,380 hours of other people's labour a year (§3.9).

| Baseline credit | Debit the baseline credit alone balances, `ρ·F·365` at ρ = 1.2 | As a multiple of a median lifestyle |
|---|---|---|
| 2 h/day | 876 h | **0.63×** |
| 4 h/day | 1,752 h | **1.27×** |
| 8 h/day | 3,504 h | **2.54×** |
| 10 h/day | 4,380 h | **3.17×** |

**At `F` = 10 and ρ = 1.2, being alive entitles a person to over three times a median material standard before they do a single hour of anything else.**

> **The consumption gate then stops binding on almost everybody.** `D ≤ ρ·(C + P)` still holds, but it is not the thing deciding who gets what. Where the economy can actually deliver that much, this is abundance and it is the intended end state (§3.9). Where it cannot, physical shortage is decided at the point of distribution instead — by a queue or a lottery (§3.8, §4.6) — and the accounting has stopped doing the work it was set up to do.

#### The band, measured

**Aequitas does not set `F`** (A8). For a given economy there is a band of `F` and ρ inside which essentials are affordable and the ledger still rations what is short. The band was measured for the US production method, with each person's demand tied to 1,380 h a year (§3.9).[^stable-band]

> **At the US production method the band is open at `F` = 10 and `F` = 14 on both essentials baskets. At `F` = 2 it is open on the narrow basket and closed on the broad one. What binds the upper edge is capacity.**

**Terms used here.** The band is `ρ ∈ [ E/(365·F) , ρ*(F) ]`. The **lower edge** `E/(365·F)` is the ρ below which a person on baseline credit alone cannot afford a year of essentials. The **upper edge** `ρ*(F)` is the tolerance above which the ledger stops rationing. The band is **open** when the lower edge sits below the upper edge, and **closed** when it sits above. The largest essentials basket a baseline credit can cover is `E_max = 365 · F · ρ*(F)`. The two baskets are the ones measured above: **narrow 516–655 h/yr, broad 826–965 h/yr.**

| `F` | ρ*(`F`) | `E_max` | As a multiple of a median **American** lifestyle | Lower edge, narrow | Lower edge, broad | The band |
|--:|--:|--:|--:|--:|--:|---|
| **2 h/day** | 1.017 | 742 h/yr | **0.54×** | 0.71 – 0.90 | **1.13 – 1.32** | Open narrow, **closed broad** |
| 6 h/day | 0.485 | 1,062 h/yr | 0.77× | 0.24 – 0.30 | 0.38 – 0.44 | Open |
| 10 h/day | 0.330 | 1,205 h/yr | 0.87× | 0.14 – 0.18 | 0.23 – 0.26 | Open |
| 14 h/day | 0.253 | 1,293 h/yr | 0.94× | 0.10 – 0.13 | 0.16 – 0.19 | Open |
| 16 h/day | 0.228 | 1,332 h/yr | 0.97× | 0.09 – 0.11 | 0.14 – 0.17 | Open |

**Worked, at `F` = 2 with the broad basket at 826 h.** The lower edge is 826 ÷ (365 × 2) = 1.13. The upper edge is 1.017. No ρ is both above 1.13 and below 1.017, so the band is closed.

**In plain words: at the US method a 2-hour baseline credit cannot cover the broad essentials basket, and baseline credits of 6, 10, 14 and 16 hours can cover either basket.** At `F` = 16 a person who works more than 8 hours is credited 24 and no more (IC-7).

**The upper edge follows the production method.** With the same energy and materials, the US method delivers 85% of what people want, so the consumption gate must ration at every `F`. The French method delivers 99.1%, the Swedish 97.4%, and the German or Japanese 101.7%, where there is no upper edge.[^band-by-method]

**Pledges lower the upper edge.** Committed backing can double a network's consumption gate (§4.6). Where a share `p` of the network's earned credit is committed as backing, the highest published ρ at which the consumption gate still rations is `ρ*(F) ÷ (1 + p)`. At `F` = 10 that is 0.330 with no pledging, and 0.165 where every earned hour is committed.[^band-pledges] The lower edge does not move with `p`, because it must hold for a person to whom nobody pledged.

---

### 5.4 Essentials are always affordable, by arithmetic first

**Two separate things make essentials reachable, and they are usually confused.**

> **1. The baseline credit's own arithmetic. A person's credit for staying alive is sized to cover what staying alive costs.** This is the ordinary case and it covers everybody, however little else they do. Nobody is assessed, nobody applies, and nobody decides they qualify.

> **2. A backstop for the abnormal case. A restriction arising from a person's standing reaches non-essentials only.**

**The second exists because of measurement error, not because of poverty.** A producer over-assigned for years would suffer real harm before §3.6 corrected the record — the shape of the [Post Office Horizon scandal](https://en.wikipedia.org/wiki/British_Post_Office_scandal). The backstop caps that exposure at restricted non-essential consumption for a period, followed by correction. It applies on the same terms to somebody found to have committed fraud (§4.7).

**The baseline credit does not require anybody to spend it on essentials.** A person may take on anything they like with it. The guarantee is that they can afford what they need, not that they must buy it.

> **The baseline credit is therefore not only a welfare provision. It is the error tolerance of the whole accounting.**

**None of this is a conformance requirement, and it must not be written as one.** Whether essentials are actually affordable in a given network depends on the value it sets for `F`, the value it sets for ρ, and what its economy can physically deliver — so it is a result a network achieves, not a property an implementation has. Setting the two dials so that it comes true is the network's job (§5.3).


---

### 5.5 The disparity ceiling — what it bounds, and what it does not

> **Inside any one trust network's books, the ratio between the largest and the smallest lifetime pledge budget *per day lived* cannot exceed `24 ÷ F`.**
>
> **It bounds pledge budgets: the hours a person can commit over a lifetime, per day lived. It does not bound consumption.**

**Why the arithmetic gives that.** A pledge budget equals the credit a person earned in their life and nothing else (conformance requirement 9). IC-7 caps any account at 24 hours of activity per 24 hours (conformance requirement 8), and every living subscriber accrues at least `F` hours a day. So every subscriber's budget per day lived sits between `F` and 24, and the ratio of the largest to the smallest is `24 ÷ F`. At `F` = 10 h/day that is 2.4.

**A pledge budget, and the part of it that a person directs at other people's work, are different numbers.** A person may pledge to themself (§4.6). A person who lives on the baseline credit alone, and who backs their own needs, has less left to direct. For a median lifestyle of 1,380 h a year at the top of the rationing band: at `F` = 10 and ρ = 0.330 they pledge 532 h of their 3,650 h a year to themself, which is 15%. At `F` = 2 and ρ = 1.017 it is 627 h of 730 h, which is 86%.

#### Why it is not a bound on consumption

**Consumption is gated by `D ≤ ρ·(C + P)`, and `P` — the backing other people pledged to a person — has no limit on any one account** (§2.5, §4.6). So a much-backed person may consume far beyond `24 ÷ F` times a life on baseline credit alone, and this system does not prevent it.

> **The only limit on `P` is the population.** Committed backing across a network can never exceed the credit its subscribers earned, which bounds the sum. It does not bound one person's share of it, and nothing here does.

#### The comparison with money

**The pledge budget for each day lived** decides what gets made. With money, the largest holdings are about 10⁶ times the median. Here the bound is `24 ÷ F`, which is 2.40 at `F` = 10, and nobody reaches it.

**Material consumption** reaches about 670 times the median with money (§5.8). Here it has no bound. It is limited only by how many people pledge to a person.

**And every living person holds some of the first**, because staying alive is credited work — which is what §4.6 calls the universal basic voice.

> **What this result is for.** It says the gap in the demand lever in one network's books is small enough to state as a single number. The question that decides whether a network works is whether `F` sits inside §5.3's band, not what the exact ratio is.

#### It is an extreme, and nobody reaches it

**`24 ÷ F` requires one person to hold 24 credited hours every single day of their life, from birth to death, without exception.** That means `24 − F` hours of work a day, 7 days a week, 365 days a year, for eighty years.

**No ordinary life comes near it.** An astronaut on an unceasing duty schedule is the shape of thing that approaches it, and only while the schedule lasts.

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

**Person N shows the second one.** An infant learning to speak is spending time on something. A network may count all of that non-baseline credit time as learning, or none of it, or some. Learning is work (§4.5), and A8 leaves the list of always-creditable activities to the network.

**The choice moves the reachable maximum:**

A network that credits a child's learning time in full has a reachable maximum of **2.400×**. A network that credits none of it has a reachable maximum of **2.085×**, so no subscriber can reach its stated ceiling.

> **A network that does not credit childhood has a stated ceiling of 2.4× that no subscriber can reach, and its most industrious subscriber falls short of it for a reason that has nothing to do with how hard they worked.**

**This is a second dial on the same number, and it was not written down before.** It belongs with `F` under OP-4 (debit tolerance) and with the always-creditable list under A8.

#### Five conditions on the bound

1. **The value of `F`, and that it is credited as a convention.** The ceiling is `24 ÷ F`, so a network with a 2 h baseline credit states a 12× ceiling. The result is only as tight as baseline credits are generous. `F` is a network choice (§4.5, A8). Every living subscriber is credited `F` whatever they actually slept, because the baseline credit's durations are a declared convention (§2.8). A network that instead credited each person's measured self-care time would have no lower bound on the smallest budget: one 6-hour sleeper at the §5.1 baseline credit would move the ratio from 2.400× to 3.000×.
2. **The network's treatment of childhood**, per the table above.
3. **No fraud manufactures hours.** IC-7 caps a day at 24 hours, but collusive hand-offs could still inflate gross hours (OP-1, service → influence). The bound assumes that channel is controlled.
4. **It is a statement about one network's books.** Nothing else.
   **And "per day lived" means the declared span of §4.4, condition 3** — back to the earliest date the evidence permits, with the baseline credited on every day of it, and the days counted as elapsed time over human subscribers. A span that starts before the credit in it, or a baseline credit that stops short of the span, is a defect in the evaluator and not a hole in the bound: ten years of 24-hour credit filed before a declared birth reads 3.00× at `F` = 10 against a span that omits those years, and 2.40× once the span is extended to cover them (`06-simulation/ceiling-challenge/RESULTS.md`).
5. **Receiving backing must never raise a pledge budget** (A3, §2.4). A budget is credit the holder earned. If backing enlarged what they could pledge, `P` would re-enter and this bound would fail exactly as the consumption claim did.

---

### 5.6 Why hoarding does not beat the bound

**Credit `C` and debit `D` are cumulative running tallies derived from the event log** (A6), and credit is never spent — a purchase adds to `D` and never subtracts from `C`, because credit is not a currency (A3).

**So `D ≤ ρ·(C + P)` is a ratio re-checked at every event, not a balance drawn down.** A person who consumes nothing for decades and then spends heavily can only bring forward their own allowance, which is bounded by `ρ·(C + P)`. There is no stored lump to release.

**At equal age, two people's cumulative credits stand in a ratio of at most `24 ÷ F`, and so do their pledge budgets.** The only spread beyond it is age — time lived, not class. A 60-year maximum worker against a 20-year person on baseline credit alone is 3 × 2.40 = 7.20× on lifetime totals, and 2.40× per day lived. Both figures describe the same two accounts; §5.5 states the bound per day lived, which is the form that holds without an age condition.

**Their consumption does not stand in the same ratio.** Consumption is gated by `D ≤ ρ·(C + P)`. Two people of equal credit consume very differently if one has been pledged to and the other has not (§5.5).

---

---

---

### 5.7 What the simulations found

- **The `24 ÷ F` bound is exact, and it does not move with ρ or with the weighting model.** ρ cancels in `ρ·24 ÷ ρ·F`.[^ceiling-sim]
- **ρ is the instrument that a network adjusts.** With each person's demand tied to 1,380 h a year, the US-method economy clears at ρ = 0.33 at `F` = 10. After a year in which capacity falls by 30%, the consumption gate of §2.5, with essentials never gated (§5.4), clears at ρ = 0.24 to 0.25, and nobody loses essentials.[^clearing]
- **The bound reads no accounts.** At `F` = 10 it returns 2.40 whatever the population contains, so it says nothing about whether fraud took place. It bounds, and it does not witness. The witness for coverage is the outside total `N` (§4.4).

---

### 5.8 The real-distribution comparison

**Money wealth reaches about 10⁶ times the median. Material consumption reaches about 670 times.** The records count only material things (§3.1), and to consume a physical thing takes time.

**A person is over the lock line when one year of their footprint is more than `ρ × 8,760` hours.** That is the most that one person can earn alone. At ρ = 1.5 the share of people over the line is 0.24%. At ρ = 0.330, the US rationing edge at `F` = 10, it is 5.1% to 17.7%, by how widely consumption is spread.[^locked] Each share is for one year, and it assumes that nobody received a pledge.

---

<!-- tag: fnd-s5 -->
## 6. Consequences

<!-- tag: fnd-s5-1 -->
### 6.1 Capitalism cannot function
**A5 (cost, not price) means there is no profit in exchange** — a thing's figure is what it consumed, and nothing may be added to it. Embodied-material debit releases on transfer; self-work nets to zero while held (§3.2). No rent, no rental income, no property speculation, no compounding capital. Not banned — structurally impossible. *Ellerman's route reaches the same conclusion independently: only people act, so only people can be responsible, so capital cannot claim a residual.*

**The exploitative employer is structurally hollowed out**. The wage-extraction employer has no mechanism to exist: credit is non-transferable, so there are no wages to pay (A3 (non-fungibility)); a thing's figure is what it consumed and nothing may be added, so there is no surplus to appropriate (A5 (cost, not price)); and a team's debit is shared by hours worked, not by rank (§4.5), so a supervisor cannot dump risk or cost onto subordinates. Workers are credited by the *system* for their hours, not paid by a boss. What survives is coordination — organizing a process, directing what gets made, controlling access to desirable projects — and that residual power is real: it is the coordinator-class problem (P4, coordinator class), and it is not the extractive employer that this system forecloses.

**What survives is competition, and the system depends on it.** A5 removes margin, not rivalry.

> **Producers compete on quality, artfulness, and efficiency. They never compete on margin, because there is no margin to compete on.**

**Doing the same thing with fewer hours, less material and less waste is the contest.** §3.7 leans on this directly, and says plainly why the lean is weaker than it looks: rival sectors auditing each other's cost constants is one pressure among several rather than a mechanism, and systemic under-costing is still open (OP-24).

<!-- tag: fnd-s5-2 -->
### 6.2 Exploitation and pollution self-penalize
Harmful production has the remediation cost of the harm, and §3.4 says where that cost lands. **There are two channels, and each gives somebody a reason to act.**

**Pollution from what a maker uses up** (fuel, power, chemicals) is on the maker, permanently (§3.4, line 1). So the maker has a reason to act. A polluter has permanent pollution debit, a poor ratio of debit to credit (§3.9), and restricted consumption of non-essentials (§5), whether or not any buyer notices.

**Pollution from a thing's own material, and from the use of the thing,** goes with the thing, to whoever holds it or uses it up (§3.4, lines 2 to 4). So the buyer has a reason to act. A thing that pollutes by its nature adds more to the debit of its holder, and a buyer has a reason to choose one that does not.

**The first channel does not depend on consumers choosing the cleaner good.** That is a weak force wherever the dirty product is the cheap one. Here the debit sits on the producer, at the source. The second channel puts the weight in the thing itself, so a product that pollutes by its nature is never the light one to hold. And the consumer signal for the first channel is not lost — the good still has a non-transferable provenance record (§4.4, §3.4), so buyers and pledgers can prefer low-pollution producers on top of the direct penalty. The incentive gradient reverses without regulation, on both channels.

<!-- tag: fnd-s5-3 -->
### 6.3 Regulators invert into services
An EPA-like body becomes something businesses **actively want**, because it helps them lower their debit-cost. Enforcement becomes consulting.

<!-- tag: fnd-s5-4 -->
### 6.4 Taxation is unnecessary
**A civil servant's work is a service to the people who consented to it. The worker is credited, and those people take on the hours in equal parts** (§4.5, §4.6).

##### An example, with the numbers

A city worker mows verges for **1,000 hours** in a year. 10,000 residents consented to the city's services. *(Illustrative digits.)*

| | |
|---|--:|
| The worker is credited | **1,000 h** |
| Each consenting resident takes on | 1,000 ÷ 10,000 = **0.1 h** |
| A visitor who walks on the mown verge takes on | **0 h** |

**No credit moves from a resident to the city, so there is nothing to collect** (A3). The resident's portion is a record of debit, like any other.

**Three things are left to the network and the municipality.**

| | Whose decision |
|---|---|
| What counts as consent to a city's bundle of services | The network's and the municipality's published rule (§2.7, §2.9) |
| Which services are essential, and so add no debit to anybody | The network's published list (§4.2). A fire service is a likely entry |
| How many services a city runs, and how much of each | Government and local law (§2.9) |

**A person who benefits without consenting takes on nothing.** That is accepted, and it follows from §2.7.

<!-- tag: fnd-s5-6 -->
### 6.5 Why the alternative-economy graveyard does not apply

A century of local currencies and time banks failed in three distinct ways. Aequitas is immune to one of them by construction, and should say so.

| Failure | What happened | Aequitas |
|---|---|---|
| **Circulation** | Ithaca HOURS businesses were *"drowning in Hours"*; Burlington Bread piled up at cafés with no way to recirculate. Scrip flows to whoever buys inputs outside the network and stops. | 🟢 **Cannot occur. There is no medium of exchange.** Credit never moves (A3); only debit moves, attached to its object. Nobody can drown in credit they cannot spend because nobody ever receives credit *from* anyone. |
| **Valuation** | Warren (1830) could not reconcile labour-for-labour with skill and disagreeableness. Time banking, 45 years on, still reports chronic skill shortage from flat-hour crediting. | **Partly.** Training is credited work (A2, §4.5), which answers skill. A pledge can name whoever does unpleasant work (§4.6). It is not guaranteed that enough people pledge (OP-16, onerousness gap). |
| **Institutional** | Wörgl's scrip was suppressed by Austria's central bank *for working*, under the legal-tender monopoly. Ithaca died when its founder moved. | 🟢 **No issuer, no notes, nothing to counterfeit** — the legal instrument that killed Wörgl does not fit an accounting system. This is the substantive reason Aequitas must never be described as a currency. Founder dependency is answered only by the universality criterion (§2.1): a mechanism that depends on one person has a special case, and must pay its own maintainer from inside the system. |

A3 therefore does three separate defensive jobs: it forbids accumulation (§6.1), it makes permanent aggregate net-debit survivable (§3.9), and it makes the circulation failure impossible.

<!-- tag: fnd-s6-6 -->
### 6.6 There are no patents, and attribution is by recognition

**Ideas replicate freely, and there is no exclusion.** Exclusion rights exist to let a holder take a profit from reproduction, and with no profit in exchange (A5) the machinery has nothing to protect.

**The right standard for attribution is *no worse than today*, not *perfect*.** Buy a painting from a gallery now and there is no video of its making. Provenance only becomes fraught in the capitalised art market, where licensing and reproduction are the revenue, and that is the layer Aequitas removes.


---

<!-- tag: fnd-pointers -->
## 7. Where the rest of the project lives

**This document states the system and nothing else.** Everything else the project holds is listed here.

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

**The version-by-version change history is held locally and is not published.** These documents state what is currently true. The history is read only when tracing when and why something changed, and nothing in the body of a core document should ever refer to it.

---

<!-- tag: fnd-notes -->
## Notes

[^chain-resolution]: [Chain resolution, results](../06-simulation/chain-resolution/RESULTS.md). Settings: a seven-step steer with illustrative digits, and a refinery on DOE process energies.

[^recompute-cost]: [The cost of a re-weighting pass](../06-simulation/ic-recompute-cost/KSWEEP_RESULTS.md), and [Joint production, the worked detail](papers/Joint_Production.md). Settings: one machine, memory only, 10⁸ events. The ratio is 0.32 to 0.39 at 3 quantities for each event, and 1.00 to 1.23 at 10. On disk it is about a tenth higher. The level changes with the machine and with how a record is stored.

[^false-passage]: [False passage, results](../06-simulation/false-passage/RESULTS.md), and [Joint production, the worked detail](papers/Joint_Production.md). Settings: one false claim at a time, checked through mass only; 6 claims on the steer and 13 on the refinery. At 5% meter noise the meter caught 91.3%.

[^deployable-hours]: [Measurements](papers/Measurements.md), "Deployable hours", and the run [Can the labour be staffed](../06-simulation/scenario-suite/Q1B_DEPLOYABLE_LABOUR.md) of 2026-08-27. The four peer figures are the US run divided by each nation's share of US hours. They are not a separate run.

[^essentials-basket]: [The essentials basket, results](../06-simulation/essentials-basket/RESULTS.md). Each range runs from care at the level of countries that cover everyone to care at the US level.

[^stable-band]: [The stable band, with demand tied to the anchor](../06-simulation/stable-band/RESULTS_KAPPA.md) and [the same at `F` = 2, 6, 10 and 16](../06-simulation/stable-band/RESULTS_PAYERS_F2-6-10-16.md). Settings: the US production method; capacity at 85% of what people want; a child's consumption counted on the child at the adult rate; no pledges. The edges are dated readings. [Measurements](papers/Measurements.md) has the other runs.

[^band-by-method]: [The band by production method](../06-simulation/stable-band/RESULTS_PAYERS.md), runs of 2026-10-30 and 2026-11-07. The peers' shares are the same physical envelope divided by each nation's debit-hours for one unit: 0.836 of the US figure for Germany and Japan, 0.858 for France, 0.873 for Sweden. The essentials baskets of the peers were scaled and not measured.

[^band-pledges]: [The band with pledges](../06-simulation/stable-band/RESULTS_PLEDGE_KAPPA.md), run of 2026-10-31. Setting: the US method, demand tied to 1,380 h a year. `p` is swept and not measured.

[^ceiling-sim]: [The disparity ceiling, stated and simulated](../06-simulation/disparity-ceiling/DISPARITY_CEILING.md). Setting: 200,000 simulated people, credit between `F` and 24 hours a day.

[^clearing]: [The clearing ρ, tied to the anchor](../06-simulation/disparity-ceiling/RHO_SWEEP_ANCHOR_RESULTS.md) and [the consumption gate on everything consumed](../06-simulation/stock-gate-clearing/RESULTS.md). Settings: `F` = 10, the US method, one population draw. Essentials are the first 826 h a year of each person's request.

[^locked]: [Q4, locked ledgers](../06-simulation/scenario-suite/Q4_LOCKED.md) and [gated against locked](../06-simulation/stable-band/RESULTS_gated_vs_locked.md). The data are the Survey of Consumer Finances for 2022, the Forbes list, and Oxfam's figures for personal footprints. The two shares at ρ = 0.330 are for two spreads of consumption, σ = 0.45 and σ = 0.80.

[^residual-denominator]: [OP-28, the residual denominator](open-problems/OP-28_dark_production_and_the_residual_denominator.md) and [producer-side splitting, results](../06-simulation/producer-side-splitting/RESULTS.md). The noise and under-declaration figures are from the run of 2026-08-31.

[^honest-label]: [The honest label, results](../06-simulation/honest-label/RESULTS.md). Setting: a game of 20 producers in which a label may be dropped. A label holds once about 4 of the 20 have one, where an unlabelled figure is discounted by more than about 2.6%.

[^joiner-margin]: [Lifetime reconstruction](../01-wiki/lifetime-reconstruction.md), "A joiner's margin at the edge of the rationing band", and [the band with children](../06-simulation/stable-band/RESULTS_CHILDREN.md). Settings: the US method; a median joiner at forty with no pledges; consumption of 1,380 h a year. No run matches the three rules for childhood exactly.

[^criteria-source]: The nearest published set is the criteria of adequacy of [Theodore Schick and Lewis Vaughn](../02-research/Schick_Vaughn_criteria-of-adequacy.md), in *How to Think About Weird Things* (1994). The research note says why this is a match and not a confirmed source. That book judges a hypothesis on testability, fruitfulness, scope, simplicity and conservatism. Universality is scope, decentralization is testability, and fecundity is fruitfulness.

[^network-examples]: [Trust networks](papers/C2_TrustNetworks.md) has the three examples in full, with the cases of a captured accreditor and of a network that one group controls.

[^median-lifestyle]: [The median lifestyle, result](../06-simulation/median-lifestyle/MEDIAN_LIFESTYLE_RESULT.md) and [the share that is healthcare](../06-simulation/median-lifestyle/HEALTH_SHARE.md). Setting: a median adult in the United States, at today's production method.
