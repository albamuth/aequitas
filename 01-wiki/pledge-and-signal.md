---
title: Pledge and signal
summary: A pledge is permanent backing of a named person, drawn one for one from the pledger's earned credit and spent once from a lifetime budget; a signal is a free statement of wanting; together they are the demand side with no price and no planner.
type: mechanism
ids: [§4.6, C8, OP-19]
status: settled
edges:
  - {rel: depends_on, to: material-flow-value}
  - {rel: depends_on, to: time-as-yardstick}
  - {rel: depends_on, to: non-fungibility}
  - {rel: depends_on, to: protocol-governance}
  - {rel: implies, to: debit-tolerance}
  - {rel: implies, to: disparity-ceiling}
  - {rel: implies, to: education-as-credited-work}
  - {rel: implies, to: no-taxation}
  - {rel: constrained_by, to: IC-7}
  - {rel: constrained_by, to: IC-8}
  - {rel: constrained_by, to: IC-9}
  - {rel: constrained_by, to: "Conformance row 9"}
  - {rel: open_under, to: OP-1}
  - {rel: open_under, to: OP-6}
  - {rel: open_under, to: OP-16}
  - {rel: related, to: op-16}
  - {rel: open_under, to: P4}
  - {rel: tested_by, to: 06-simulation/pledge-reserve/RESULTS.md}
  - {rel: tested_by, to: 06-simulation/stable-band/PLEDGE_BAND_RESULTS.md}
  - {rel: source, to: "Foundations §2.4"}
  - {rel: source, to: "Foundations §2.5"}
  - {rel: source, to: "Foundations §4.6"}
  - {rel: source, to: "Foundations §5.5"}
  - {rel: source, to: "Overview §4"}
  - {rel: source, to: 00-strategy/open-problems/OP-9_calculation_reply.md}
  - {rel: source, to: 00-strategy/papers/Pledges.md}
  - {rel: source, to: 02-research/Problem_pledge-inflation.md}
---
# Pledge and Signal

> **Version:** 0.3
> **Date:** 2026-11-20

> The two ways credit-earners direct what gets made next. A **pledge** is *a permanent, non-revocable grant of backing*, spent from a lifetime budget equal to earned credit. It names a person, or the conditions that will name one person or more. A **signal** is a free, unbacked "I want this." Together they are the demand side of the economy — with no prices, no planner, and no board.

**Axiom A3 ([non-fungibility](non-fungibility.md)) covers the pledge, and Foundations §2.4 defines it.** A pledge is not a transaction: it is not a record of goods, of a service, or of enrichment, and it moves no debit. Backing that is awarded only rises. It cannot be taken back, reassigned, traded or lent, and a purchase takes nothing from it.

Aequitas keeps **cost** and **demand** strictly separate (see [material-flow-value](material-flow-value.md)): cost measures what a thing took; pledges and signals reveal who wants it. This page is the demand side.

## Pledge vs. signal

| | **Pledge** | **Signal** |
|---|---|---|
| Says | "I put an hour of my credit behind making this happen" | "I want this to exist" |
| Drawn from | your earned credit, **1:1** | nothing |
| How much | exactly one hour pledged per hour worked | plenty — signal freely |
| Familiar as | a wishlist that funds; choosing your GP; crowdfunding; commissioning a job | likes, reviews, applause |

**Why pledges are 1:1 and signals are plentiful:** the credit you put behind things can never exceed the credit you earned, or people would back work with hours that aren't really there ([IC-8](event-record.md)). Signals have no such constraint, so they should be abundant — they reveal your *whole* preference ordering, not just the top slice a scarce pledge can express.

## What a pledge actually is *(Foundations v0.14 — pledges made permanent)*

A pledge is **not** a purchase, **not** a spend of your credit, and **not** a promise to buy. It is **permanent, non-revocable backing**:

- **Your credit stays yours, but a separate allowance is spent.** A pledge puts credit *behind* something — like naming a beneficiary, not handing over your balance. What it spends is *pledging-power* — a **lifetime budget equal to your earned credit, drawn down once**. A pledged hour is gone from that budget for good.
- **To the receiver it is backing, not credit.** It raises what the receiving person or co-op [may take on](debit-tolerance.md), so a fixed cost bites less. The debit itself does not move to the pledger and does not vanish — it stays where it was incurred (e.g. holding-time-split on a facility's holders, [debit-taxonomy](debit-taxonomy.md) §4.5); the pledge only *cushions* the bite.
- **It is permanent — you can't take it back.** The receiver can rely on the backing and get on with the work; it won't vanish under them. The discipline is *at pledge time* — because a pledge is a real, one-time expense, nobody pledges frivolously or floods the system for free. An unspent pledge to an abandoned task is **burned**, not returned.
- **Buying is a separate act.** Where pledged work yields a held object, taking that object loads its [property-debit](property-debit.md) on **whoever accepts possession** (§3.2) — pledge or no pledge, and not necessarily the pledger.

**A person who receives a pledge may give a reward for it.** The reward is a gift, and its debit stays with the giver. A maker gives a chair that reads 20 h to a person who pledged 20 h, with no hand-off recorded. The pledger's debit rises by 0 h. All 20 h of the chair's debit stay with the maker, so the maker gains no material thing. A reward can also be a benefit that is not a thing, such as the first right to buy (Foundations §2.4).

**A pledge need not involve an object at all.** Pledge two hours toward mowing a public verge. Someone mows for an hour, shows proof, and **receives 1 hour of backing**. The hour is recorded. It does not count as credit, because no receiver asked for it. No object changed hands and no debit moved. **A pledge summons work.**

### Pledged work with no receiver earns the backing, and does not count as credit

> **Work that a pledge named, and that nobody asked to receive, earns the pledge as backing. The same work done for people who consented to it counts as credit, and they share its hours** (Foundations §4.6).

**Terms used here.** `F` is the floor: the hours a day a network counts as the work of staying alive. `C` is a person's credit. `P` is the backing pledged to them. The gate limits what a person may take on, and it reads `C + P`. A person's **pledge budget** equals their lifetime credit.

**One person mows public verges for 1,000 hours in a year**, in a network with `F` = 10, which is 3,650 hours of floor credit a year.

| | `C` that year | `P` gained | Pledge budget gained | Who takes on the hours |
|---|--:|--:|--:|---|
| Residents pledged for the mowing. Nobody asked to receive it | 3,650 h | 1,000 h | 3,650 h | Nobody |
| The mower works for a city, and 10,000 residents consented to its services | 4,650 h | 0 h | 4,650 h | Each resident, 1,000 ÷ 10,000 = **0.1 h** |

**In plain words: both mowers may consume about the same, because the gate reads `C + P`. Only the city's mower gains pledge budget, which is the say over what gets made.**

- **What counts as consent to a city's services** is the published rule of the network and the municipality. A visitor who walks on the mown verge has 0 hours.
- **A service on a network's essential list needs no receiver's consent.** A network whose list has the fire service credits the firefighters and adds no debit to anybody.
- **A free performance has no receiver.** Its performers may still receive backing from a fund that people pledged to, on the conditions the fund published.
- **Work on things held in common earns less say.** Over 40 years at 1,000 hours a year, the pledged mower has 40 × 1,000 = **40,000 hours** less pledge budget than the city's mower. Whoever can gather consent, such as a city, turns work into a say. That is P4 (coordinator class).
- **A pledge makes no new pledge budget.** The total budget in a network grows only through work that a receiver accepted, through essential care, through enrichment that the network has ratified, and through the floor.
- **A pledge should say exactly what it is for.** A fund can hold pledges uncommitted until a published budget is met. A company of ten asks for 20,000 pledged hours, for equipment that adds 10,000 hours of debit at ρ = 0.5. No hour is passed to a member until the pledges cover the budget (Foundations §4.6).
- **Pledges are where growth comes from.** Nothing is sold for more than it cost, so the push to make a new thing comes from pledges. Each hour of credit balances ρ hours of debit, and gives its holder one hour to pledge.
- **A research fund is pledges that the network holds and releases**, as a bank holds the money for a grant. A researcher under it gains backing and no credit. The people who control a network decide what its fund releases (Foundations §2.3).

## What a pledge names, and when it becomes backing

> **A pledge names a person, or the criteria under which a person will be named.** Until a person is named it backs nobody. **Once a person is named the backing is committed, consumable, and unchangeable.** Whoever fulfils the pledge's conditions gets the backing.

| What it names | When it becomes backing |
|---|---|
| **A person** — anyone, **including the pledger** | at once |
| **A fund, cause, initiative or organisation** | only when distributed to named people |
| **Criteria that will name a person** — *"whoever mitigates harm from this task"*, *"whoever a panel judges to have solved this"* | when the criteria name somebody; otherwise it lapses |

**The budget is spent at pledge time in every row**, and an undistributed pledge lapses. **Where a pledge states no criteria, the backing goes to whoever did the named work, by hours worked** — A1 rules out the fund itself, A2 rules out any basis weighing one worker's hour above another's, and the [statistical-coverage](statistical-coverage.md) rule against dividing by a head count rules out an equal split.

**Criteria may be any conditional thing, including a judging panel.** That is how an X-Prize works, and no rule written in advance could replace it. **The one condition is that criteria are published before the pledge is made.**

### Over-pledging unwanted work

**Pledge more for the jobs nobody wants, and that backing goes to whoever does them.** Nobody's hourly credit changed ([non-fungibility](non-fungibility.md), A2) — what changed is how much backing others chose to put behind them, which is demand deciding rather than a rate.

**A pledge may have conditions:** *"this part goes to whoever cleans up any harm this job causes within thirty years."* If nothing goes wrong, that part lapses and nobody's gate ever held it. **Note who that names — the mitigator, not necessarily the victim. Whoever writes the criteria decides.**

> **This reaches boring work as well as dangerous work**, because a pledge can simply name whoever does the dull job. The withdrawn contingent reserve could not: only hazard leaves a causal tail for cover to attach to, which is why the tedium half of [OP-16](op-16.md) stayed open under it.

## What it's for

- **A decentralized demand signal** — the job [prices](cost-not-price.md) do, split back into its two honest halves.
- **A purpose for surplus.** Credit can't be accumulated into wealth ([non-fungibility](non-fungibility.md)), so a high producer directs what gets made instead of hoarding.
- **Funding the front-loaded and the speculative** — education, research, films, and [capital](debit-taxonomy.md); a large enough pool of pledges *is* an X-prize.
- **A universal basic voice.** Because staying alive is credited work, every living person gets some pledging-power simply for being alive — an equal baseline say in what society makes next.

## Who games this

- **Fractional-reserve pledging** — pledging more hours than you have earned. Blocked by the 1:1 cap ([IC-8](event-record.md)).
- **Influence pumping** — manufacturing gross fake hours to pump pledging-power. Bounded by the 24-hour cap (IC-7) and a wrecked efficiency ratio — *and* now by permanence: pledging spends a finite lifetime budget, so a pumper can't pledge for free and pledge-farming needs real colluders burning real budget on the public ledger. Narrowed but not fully closed — residual is [OP-1](open-problems.md).
- **Signal flooding** — cheap, unbacked signals generated at scale. Projection-side, parked as **OP-6**.

## Depends on

- [material-flow-value](material-flow-value.md)
- [non-fungibility](non-fungibility.md)

## Consequences

- [front-loading-rule](front-loading-rule.md)
- [debit-tolerance](debit-tolerance.md)

## Open questions

- OP-1 — how pledging-power becomes influence without becoming a currency
- OP-6 — signal aggregation without a popularity plutocracy
- ~~C5 — pledge reversion / retraction target~~ **resolved:** pledges are permanent and unspent ones burn, so nothing reverts.


## Pledge mechanics, in full

> **Moved here from Foundations §4.6 on 2026-08-27, when §4, §6 and §7 were consolidated into one section. The rule itself stays in Foundations §4.6. This page has the worked detail.**

<!-- tag: fnd-s6-4 -->
### 6.4 Pledges and signals

Credit-earners direct what gets worked on next. Two distinct instruments, distinguished by one test:

> **Is it paid for, 1:1, from earned credit?**

| | **Pledge** | **Signal** |
|---|---|---|
| Says | "I authorize this work" | "I want this to exist" |
| Drawn from | earned credit, 1:1 | nothing |
| Rate | **1 hour pledged per hour earned — a finite lifetime budget, spent once** | *n* per hour earned, or unbounded |
| Permanence | **permanent, non-revocable** | — |
| Analogue | a wishlist that funds a run; choosing a GP; crowdfunding; commissioning a task | likes, ratings, applause |

**A pledge authorises work, and is drawn 1:1 from earned credit — it need not involve an object or move any debit**. The old framing ("I will absorb this debit") was too narrow. Concrete case: a resident earns 4 credit-hours and **pledges 2 toward mowing the public verge on their block**. Someone with a mower sees the pledge, mows for an hour, submits evidence, and **receives 1 hour of backing**. 1 pledged hour remains for a later mow. The hour is recorded, and it does not count as credit, because no receiver asked for it (the two mowers, above). *No object changes hands and no property-debit moves.* The pledge **summoned an hour of work** and drew an hour from the pledger's lifetime pledging-budget to do it — without spending or transferring the underlying credit, which stays on the pledger's ledger. **A pledge is permanent and non-revocable, and is not a promise to buy.** Where the pledged work *does* yield a held object, taking that object is a *separate* act: whoever accepts possession takes on its property-debit against their own credit and backing (§3.2), whether or not they pledged. That is the ordinary possession rule, not what *defines* a pledge. What defines a pledge is that it is drawn 1:1 from earned credit (IC-8).

**Pledging is deliberately messy, and that is fine.** There will be unfulfilled pledges, frivolous pledges toward trivial or unverifiable tasks, and people learning to pledge well. Coordination groups and pledge-influencing politics will emerge around it. None of this is a defect: **pledges are the job-creating demand lever**, and a lever people organize around is a lever that works.

**Why pledges must be exactly 1:1.** A person's pledges are permanent backing they confer on receivers, and every hour of it is drawn from a **finite lifetime pledging-budget equal to their lifetime earned credit**; the 1:1 cap (IC-8) holds cumulative pledging to that credit. Let it exceed and you get **fractional-reserve pledging** — more permanent backing granted across the network than the pledgers' credit can stand behind. This is a solvency constraint, not a preference. It also happens to be the only stationary value: pledging power created per period is *kL* and consumed at most *L*, so any *k* > 1 diverges until pledges filter nothing, and any *k* < 1 shrinks the directed economy to zero. **Because the budget is spent once and never refunded, pledging is itself a real sacrifice — which is what re-arms the influence guard: an influence-pumper can no longer pledge for free (tightening OP-1), and pledge-farming a task now requires real verified colluders each burning their own finite budget, visible on the public pledge ledger (§4.7).**

**Why signals should be plentiful.** Under 1:1 you can only signal for as much as you personally worked, so you signal your top priorities and the system learns nothing about your second tier. Cheap, abundant signals **reveal the full preference ordering rather than just the top slice.**

**What pledging is for:**

- **A decentralized demand signal.** Cost says what a thing takes; pledges say who wants it. Aequitas obtains this with no prices, no central optimizer, and **no Iteration Facilitation Board** — the standing body Parecon requires and [is attacked as implausible for](https://ejpe.org/journal/article/view/867).
- **A purpose for surplus.** A high producer whose ceiling far exceeds their appetite can *direct what gets made* instead of accumulating, which A3 (non-fungibility) forbids by design.
- **Funding education and speculative work** (§4.5, §4.5).
- **Collective prizes.** An X-Prize needs no oligarch or patron — a large enough pool of pledges is a crowdfunded bounty. Enterprise remains genuinely risky, as it always has been, and innovation has always flourished under that risk.

**Self-care pledging-power — a universal basic voice**. Self-care (§4.5) is credit in full, so like all credit it generates **pledging-power** as well as consumption headroom (§5). Every living human therefore directs some share of what society works on next simply by being alive — a **universal basic voice**. Because the floor is equal for all, the spread of pledge budgets per day lived is bounded at `24 ÷ F` (§5.5). **That bounds the say over what gets made, not consumption**, which nothing here limits.

**Routing is a standing pledge, and it needs consent** (Foundations §4.6). A subscriber may commit a stated share of their budget, as it accrues, to published criteria such as basic-needs work. **A network may offer this at subscription and may not apply it by default**, because nobody pledges by default and nobody pledges automatically. A subscriber who is never asked, or who cannot consent, such as an infant, has made no standing pledge. A standing pledge to a sector backs nobody until its criteria name a person.

**Worked, at `F` = 10 h/day.** Self-care accrues 3,650 h of budget a year and 292,000 h over 80 years. A 50% standing pledge accepted at age 20 commits 0.5 × 3,650 × 60 = **109,500 h** and leaves 182,500 h to direct. A network applying 100% by default would spend all 292,000 h with no consent, and that is not available. **A network offering one standing pledge to everyone writes the criteria for much of the population's budget**, which is a P4 (coordinator class) surface.

**Approval never gates credit — but *verification* gates its realization**. The work is **always recorded**: an event is logged the moment work is done, so origin closure holds and unpledged wheat still has a grower (A7, IC-3). What a pledge buys is **authorization and backing** for the work — a permanent grant, but still not a guaranteed sale; whoever ultimately takes the resulting good has it against their own credit and backing (§3.2, §4.6). But a recorded credit **realizes** — begins counting toward the worker's position — only when the output is **verified**, exactly as A7 already gates an estimated position on observation. This is *verification, not approval*: no committee judges the work worthy; the trigger is objective evidence the output exists. See §4.6 for how, for a physical good, that verification *is* the hand-off. **For a service that is not essential, the verification is the confirmation of a receiver who asked for it.** Essential care, self-care, and enrichment that the network has ratified count when the network's evidence rule for them is met (Foundations §4.6). Verification asks whether the work happened and whether a receiver accepted it, and never how much anyone valued it.

---

## The contingent reserve — withdrawn 2026-09-18

> **Author ruling. It was a trust network's ruling, not this system's.** Foundations §4.6 withdrew its own version and keeps the case only as a worked example of what a network decides.

**What stopped being foundational.** Non-consumable surplus · the pro-rata-by-task-hours split · the physical-trace causation test · the cohort convention for diffuse harm · buffer-not-shield. **Each is now a condition a network may write into a pledge's criteria**, and none is imposed here.

**Why it was not foundational.** The §2.9 dial test: the accounting is identical whether or not a network runs a reserve. **Conservation holds, the gate runs, the leftover rule runs.**

**The sim that tested it**, `06-simulation/pledge-reserve/pledge_reserve.py`, now tests one example among many rather than a rule.

## Who holds the demand lever, in full

> **Moved here from Foundations §4.6 on 2026-08-27, when §4, §6 and §7 were consolidated into one section. The rule itself stays in Foundations §4.6. This page has the worked detail.**

<!-- tag: fnd-s6-4d -->
### 6.4d Who holds the demand lever

**Terms used here.** The **demand lever** is whatever decides how much of a thing gets made. A **pledge** is a request for work, drawn 1:1 from hours the pledger has already earned, spent once from a lifetime budget (§4.6).

#### The objection this answers

> *Cost says what a thing took. It does not rank two people who both want the last one. Without a price, what decides how much gets made and who gets it?*

This is the standard reply from economics, and it rests on three assumptions. **All three are false in a concentrated market.**

| The assumption | What is actually the case |
|---|---|
| **Scarcity is a physical fact the price reports.** | Much scarcity is produced. Supply is held back to hold the number up. |
| **Demand is a fact the price reports.** | Demand is manufactured, at scale. That is what the whole advertising industry is for. |
| **A price is therefore an honest reading of what people want.** | In a concentrated market the same firms set supply *and* work on demand. **The price partly reports its own producer.** |

**This is not a new claim, and it is not a left-wing one.** Fernand Braudel's economic history separates two layers: **market towns**, where many small sellers meet and price settles from below, and above them a small number of large operators who set prices instead of taking them. [Manuel DeLanda's summary](https://nettime.org/Lists-Archives/nettime-l-9610/msg00025.html) of that layer is direct: capitalism *"has always engaged in anti-competitive practices, manipulating demand and supply in a variety of ways."* **He calls the upper layer an *anti*-market, and so does this project.** See `02-research/DeLanda_markets-antimarkets.md`.

> **So the objection assumes the price is a clean instrument. It is not. Aequitas is not replacing an honest demand signal with a worse one. It is replacing a signal that is partly written by the seller.**

#### What pledges change

**A pledge cannot be manufactured by a seller.** It is drawn from hours the pledger worked, it is spent once, and it is public (§4.7). A firm cannot advertise a pledge into existence, because a pledge costs the pledger something real that only they can spend.

**And the lever is distributed far more evenly, which is measurable.**

| System | How concentrated the demand lever is |
|---|---|
| Money | Top-tail wealth reaches about **10⁶ ×** the median (SCF 2022 + Forbes, §5) |
| Aequitas | Pledging power per day lived cannot exceed **24 ÷ F ≈ 2.4 ×** at a 10-hour floor — and that is an **absolute maximum nobody reaches.** A very hard working life reaches about **1.6 ×** (§5.5). **This bounds pledge budgets, not what anybody consumes; Foundations §5.5 says why a budget is not the whole say** |

**That is the argument in one line: the demand lever moves from a distribution with no upper bound to one bounded at about 2.4 ×.** Every living person holds some, because self-care credits everyone (§4.5).

#### Two examples, with the numbers

**Example 1 — a person wants their grocer to stock radicchio.**

They tell their device. Under presets they set earlier, it pledges **0.5 h** toward getting radicchio to that grocer.

| | |
|---|---|
| Work to put one extra box on the shelf — pick, load, the truck's extra time, unload, stack | **≈ 2 h** |
| Pledges needed | 2 ÷ 0.5 = **4 people** |
| Cost to one person, against a budget growing ~5,450 h a year | **≈ 0.009% of one year** |

**Four wishes fill one box.** A haulier reads the pledge, adds a box, and the grocer accepts it. **Nobody planned this and no price moved.**

**Example 2 — an artist posts a street-art photograph.**

**5,000 people like it.** Their apps convert likes to pledges under presets they chose.

| | |
|---|---|
| Backing raised | 5,000 × 0.1 h = **500 h** |
| The artist's next work — materials and travel | **300 h** |
| Surplus | **200 h** |

**The surplus is backing the artist can use**, unless the pledgers attached conditions to it. **So somebody well-liked can end up with a lot of backing, and Aequitas does not prevent it** (§5.5). What that backing cannot do is earn: it cannot be lent at interest, rented out, charged for, or used to hire anybody.

> **⚠️ A design point that matters, found while working these numbers.** A **flat rate per like** does not discipline anything. At 0.1 h a like, a person earning 5,450 h a year could give **54,500 likes a year** before their budget bound. **The sound preset is a share of a budget:** *this like costs (my art budget) ÷ (likes I give this period)*. Allocate 50 h a year and give 500 likes, and each is 0.1 h; give 5,000 likes and each is 0.01 h. **It normalises itself.** A network offering the flat preset is offering a broken one.

#### Two checks against existing rules

- **Does example 2 let feedback buy credit?** **No.** §4.2 forbids *credit* from realising on feedback, which would make likes a currency (OP-8). **A pledge is not credit.** It backs a named person and is drawn 1:1 from hours the pledger already earned. Auto-routing your own pledging budget is the same permitted move §4.6 already describes for self-care.
- **Does it create a popularity contest?** **Yes, and that is the known open problem OP-6 (feedback mechanics), not a new one.** Whoever is already liked attracts the most pledges. The bound is that every pledge costs a real person a real hour from a finite budget, and the ceiling above holds. **Registered, not solved.**

#### What this does **not** answer

> **Two people, one radicchio. Pledges say how many get grown. They do not say who gets the last one.**

That is a distribution question and it has a separate answer: a queue, a lottery, or pledge-priority, decided at the point of distribution (§5, §3.8). **Cost states what a thing took. Who receives a physically scarce output is a different question, and this document deliberately does not settle it.**

**Full statement of the reply, including the Mises and Hayek arguments:** `00-strategy/open-problems/OP-9_calculation_reply.md`.

---
*Status: settled (Foundations v0.47 — a pledge names a person or the criteria that will name one; committed backing is consumable; the contingent reserve is withdrawn)*
*Source: `00-strategy/Aequitas_Foundations.md` §4.6 (pledges and signals), §4.5 (the lifetime pledging budget) · IC-8 and IC-9, now conformance row 9*

---

## When a task attracts more pledges than it costs

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.6, on 2026-11-20. The words are unchanged.

#### When a task attracts more pledges than it costs

**The surplus is backing like any other, and it commits to whoever the criteria name.** Where the criteria are silent it commits to the doers, by hours worked on that task.

**Aequitas does not decide what those criteria are, and a network does.** The example below is what a network would rule on, not a rule this document imposes.

##### An example, with the numbers

**A toxic cleanup. 200 people pledge 50 hours each, under criteria published before anybody pledged.**

| | Hours |
|---|--:|
| Pledged in total | 10,000 |
| *The task's own cost, to whoever does it, by hours worked* | 6,000 |
| *The rest, to whoever mitigates any harm this task causes within 30 years* | 4,000 |

| When | What happens | Whose gate |
|---|---|---|
| **Year 1** | Three workers do the cleanup, 2,000 h each | **6,000 h committed**, 2,000 each. Consumable and unchangeable |
| **Year 12** | A worker falls ill. A clinic treats them | **4,000 h commits to the clinic's staff** — the mitigator, not the victim |
| **Year 30, and no harm arose** | Nothing triggered the second criterion | **Nobody's, ever.** It lapses |

**The pledgers spent 10,000 hours of budget on the day they pledged, in every branch.** What varies is who ends up named.

**Note who the second criterion names.** It does not have to be the injured party. **Whoever writes the criteria decides**, and a network that wants cover to reach the victim writes it that way instead.

**What this buys.** Onerousness has two halves. **Society de-risks the toxic-cleanup worker exactly to the extent it pledges for the work**, with no wage premium, no rate-scaling and no rating authority. **And the tedium half is reachable now too**, because a pledge can simply name whoever does dull work. That is a change from the earlier rule, under which only hazard left a causal tail for cover to attach to.

> **A2 is untouched.** Backing is not credit. **An hour that counts as credit counts as one hour, however filthy the work** (A2). What changes is how much backing other people choose to give them, **which is demand deciding rather than a rate.**

---

## A standing pledge, and what it needs

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.6, on 2026-11-20. The words are unchanged.

##### A standing pledge, and what it needs

> **A subscriber may make a standing pledge: one act that commits a stated share of their pledging budget, as it accrues, to published criteria.** It is a pledge like any other. It needs the subscriber's consent, and it is made when they consent to it, never by a network's default.

**So a network may offer routing, and it may not apply it.** A network can offer a standing pledge toward basic-needs work at subscription, and a subscriber can accept it, refuse it, or take part of it. **A subscriber who is never asked, or who cannot consent, has made no standing pledge**, and their budget stays theirs to direct. An infant is the clear case, by the paragraph above.

**A standing pledge to a sector backs nobody until its criteria name a person**, as the table above says of any pledge to a fund or a cause.

###### An example, with the numbers

**A network with `F` = 10 h/day.** A person's self-care alone accrues 10 × 365 = **3,650 h** of pledge budget a year, and **292,000 h** over 80 years.

| | What is committed | Budget left to direct |
|---|--:|--:|
| Never asked, or refused | 0 h | **292,000 h** |
| Accepted a standing pledge of 50% of self-care budget, at age 20 | 50% × 3,650 × 60 = **109,500 h** | 182,500 h |
| A network applies 100% by default | **Not available.** No consent was given, so no pledge exists | 292,000 h |

**In plain words: the third row is the one this section forbids.** It would spend 100% of a floor-only life's say over what gets made on the strength of the network's setting.

**What routing still buys, and what it costs.** The pledges of everyone who accepts a standing pledge to essentials fund essential provision from the act of staying alive. **How many accept is now a measure of how many want it**, which a default could never be.

**⚠️ A network that offers one standing pledge to every subscriber writes the criteria for a large share of the population's budget.** That is a coordinator with real power over what gets made, and it is the same P4 (coordinator class) surface as the large discretionary fund above. **Publishing the criteria before anyone accepts makes that power visible. It does not remove it.**

**Consent gates the hours. It does not gate the list.** The same network also writes the list of which needs count, and writing a list is a signal: it is drawn from nothing, spends nobody's budget, and needs nobody's consent (the table above). **So the signal leg is the same P4 surface through a second door, and consent closes only the pledge leg.** A network of 1,000,000 subscribers at `F` = 10 accrues 3.65 × 10⁹ h of budget a year; if 60% accept the offered standing pledge (an illustrative share), 2.19 × 10⁹ h of consented backing is directed by criteria one party wrote. The public pledge ledger (§4.7) shows what each listed need received. **It cannot show a need that was never listed.**
