# C2 — Trust Networks: the implementers of Aequitas

> **Version:** 0.2
> **Date:** 2026-10-25
> **Status:** First assembly. Every ruling here is settled and folded into Foundations v0.17; this document gathers them in one place because they were decided across a dozen separate sections. **One thing remains open and it is named in §11: OP-10 (weighting-model governance).**
> **⚠️ Dated note, 2026-11-18.** Since Foundations v0.72 a network's own work is a service to its subscribers. Its workers are credited, and its subscribers, who asked for the work by subscribing, carry its hours in equal parts (Foundations §4.7). The sentence on funding below keeps its original words as a dated record.
> **Depends on:** `Aequitas_Foundations.md` §2.6, §3.3, §3.3a, §4, §4.1–§4.8 · `Aequitas_Conformance.md`
> **Companion:** `C2_information_capture.md` — the reasoning behind §6 below, including a retracted proposal kept on purpose.

> **⚠️ The event-log paper was retired on 2026-08-28.** References to `EventLog §…` below are historical and no longer resolve. **The arithmetic constraints IC-1 to IC-12 are now conformance rows in [`Aequitas_Conformance.md`](../Aequitas_Conformance.md) §2**, which carries a label map; everything else it held is in Foundations. The archived paper is `99-archive/Aequitas_EventLog_v0.10.md`.


---

## 1. Why this document exists

**Aequitas is a system in the sense that capitalism is a system** (Foundations §2.6 — the scope boundary). It is not an organisation, a protocol, a piece of software, or a body anyone joins. It is a set of principles about how cost is accounted for.

**Principles do not keep books. Somebody has to.**

> **The trust network is the implementer of Aequitas. Cost accounting is the principle; records and data collection are the praxis, and trust networks are who execute it.**

**Nothing in this project works without them**, and that is easy to miss reading the Foundations, where they appear scattered across a dozen sections. Every mechanism in Aequitas — the event log, the integrity constraints, the estimates, the recomputation, the ratio gate — describes something a trust network *does*. The theory says what is true. **The network is where truth-telling actually happens or fails to.**

---

## 2. What a trust network is

**A laboratory, not a bank.**

> **Its goal is truth. Its motive is consensus rather than competition. A network whose methods let fraud through is *helped* by another network sharing the methods that catch it.** (Foundations §4.8 — federation.)

**This does not rest on anyone being virtuous.** In an interoperating pair, a bad method in one contaminates the books of the other. **The neighbour's interest in helping is selfish.**

The distinction matters more than it sounds, because the wrong analogy generates the wrong safeguards. Banks compete for customers, hoard advantage, and are disciplined by exit. Laboratories publish, replicate, and are disciplined by **replication**. *Reasoning from the banking analogy produced four proposals in one session that all had to be withdrawn — see `C2_information_capture.md` §11.*

**Level 2 of the verification ladder** (Foundations §4) is where trust networks live: *reputation and stake over a social graph, treated as an emergent market of trust networks where auditing is credited work.*

---

## 3. What a trust network does — the eight verifications

Everything a network does reduces to these. For each, what must be shown to check it.

| # | Verifies | Shown to check it |
|---|---|---|
| 1 | **Uniqueness** — this account is one human | A proof of personhood |
| 2 | **Liveness** — this human is alive, for the self-care floor | A proof of life |
| 3 | **Hours ≤ wall clock** — IC-7, the 24-hour cap | Claimed intervals in a window |
| 4 | **Event arithmetic** — IC-1 mass balance, IC-2 energy balance | The event's own inputs and outputs |
| 5 | **Origin closure** — IC-3, every parcel traces to a reservoir or a genesis entry | The parcel's ancestry chain, which travels with the parcel |
| 6 | **Custody** — IC-5, exactly one holder at any instant | A hand-off attested by both sides |
| 7 | **The ratio gate** — `D ≤ ρ·C` at transaction time | The person's totals |
| 8 | **Provenance** — that an estimate cites a real method and tally | `method_ref` and the tally it points at |

**Items 4, 5 and 6 need no trust model at all.** IC-1 through IC-9 are pure arithmetic on the log — no reputation, no authority, only the ability to recompute (Foundations §4.3). **Item 7's gate is evaluated at transaction time**, so a later correction changes future room and never the validity of a completed act (Foundations §3.3 — the transaction-time rule).

---

## 4. What a trust network holds

**Everything. That is the job.**

> **Trust networks build and maintain the databases.** Records of material flows, workplaces, people, events, and world data such as pollution measurements. **Every hand-off of a thing is a transaction record. Each service given and received is a record. Each pledged credit is a record.**

| Class | Contents |
|---|---|
| **Material flows** | extractions, transformations, transport, emissions |
| **Transactions** | every hand-off — custody changes, IC-5 |
| **Services** | given and received; no parcel moves, the record still exists |
| **Pledges** | permanent and non-revocable, drawn from a lifetime budget |
| **People** | accounts, uniqueness, liveness, hours |
| **Workplaces** | the sites and institutions where events happen |
| **World data** | pollution measurements, ambient stocks, reservoir readings, the independently-known totals *N* used to estimate the unmeasured |

**That last class is the one people miss.** A network holds not only its members' records but **measurements of the world**, which is what makes coverage reconciliation computable at all. **The database is not a registry of people. It is a description of a region's material life, of which people are one part.**

*Data minimisation is not available to this system and never was.* A7 (universal accounting) requires the records to be complete; §3.3 recalculates history when science improves; and §4.4 reconstructs a person's position back to birth. **None of that runs over deleted records.**

---

## 5. What a trust network publishes

**To be trustworthy, a network publishes its estimating numbers, its methods, and anonymised data covering all of its participants.** Its books are in the light (Foundations §4.7 — what a network owes).

**Tallying is algorithmic**, and that is what makes the citation requirement enforceable. Against a human process, "cite your method" is an aspiration. **Against a published algorithm it is a version number**, and `method_ref` has something concrete to point at.

**How much to reveal about institutions, co-ops and individual businesses is the network's own call**, balancing the confidence transparency earns against the privacy its members want.

> **The dial is publicity, not retention.** "What do you keep?" has one answer — everything. **"What do you show?" is the real question**, set per record class and published.

**⚠️ And it cuts both ways.** Anonymised participant data becomes *more* re-identifiable the more of it there is. **Publishing more to earn trust also publishes more to de-anonymise.** A network is choosing on that axis whether it means to or not.

---

## 6. Privacy is the network's choice

> **Each trust network sets its own privacy practice. Aequitas states the principles and does not dictate the implementation. Compatibility between networks is a matter for those networks to negotiate.** (Foundations §4.7.)

**The working shape is the payment intermediary.** A card network facilitates a transaction in which neither party learns the other's private details. The intermediary knows both sides; the counterparties know a token and an outcome.

**A network may also choose the opposite** — radical transparency, no personal privacy at all. Nothing in the axioms forbids it.

**This is the third dial of the same kind as ρ (the tolerance rate) and `F` (the self-care floor).** Aequitas reads all three and sets none, because a global privacy constant would be exactly the central authority A8 forbids.

**Opacity is priced, not forbidden.** A counterparty re-computes a claim through its own model and discounts what it cannot verify, so heavy opacity makes a network's members' claims trade at a discount elsewhere.

### 6.1 Identity — uniqueness, not identification

> **The network must determine only that a person is unique.**

Secure identification at the point of transaction — a card chip, a biometric, whatever the rung supports — is *how* a network satisfies itself. **Bank practice today is a working basis, and ensuring individuality is in the network's own interest, not a rule imposed on it.**

**Multi-network accounts are legitimate.** One person may hold an account on Alpha and another on Beta. **That is not two credits; it is one life, counted twice** — and given similar standards and the same records, the two accounts converge on the same content, which is what makes a merge tractable.

---

## 7. How a trust network is funded

**It isn't, in the sense the question usually means.**

<!-- struck-ok: a dated record of the wording before Foundations v0.72; see the note at the top of this paper -->
> **Funding, in Aequitas, is simply the recognition of an activity as creditable.**

There is no treasury, no allocation, no grant. Audit work is work; recording is never gated on approval (A7), so **the credit for doing the work was never scarce and never needed a funder.**

**What *is* scarce is demand and verification.** A **pledge** says someone wants the work done. **Verification** decides when the credit realizes. Participants may pledge toward the network's own infrastructure like any other work.

### 7.1 The bootstrap

A trust network is the basis on which all accounting rests, so it cannot be paid by an accounting that does not yet exist. **The network is created first. Assigning founders credit afterwards is the network's own decision.**

**This is not a special case.** A genesis entry already admits a thing that existed before the ledger, at an estimated cost, open to supersession. **The network's founding is that same move, aimed at the network.**

### 7.2 The founding record

**Aequitas does not prescribe what it must contain.** A network may write it up carefully, document it thinly, say *trust me* and offer nothing, or **take no credit for setting itself up at all.** All four permitted; none equivalent.

> **A network's traction rests on which it chooses. It thrives or dies on its ability to deliver the truth, or the nearest to truth it can manage.**

**It stays bounded regardless:** IC-7 caps founding credit at wall-clock hours × founders, checkable with a calendar; it is publicly recorded and re-computable; and since credit is non-transferable, over-crediting buys only consumption room, bounded by the disparity ceiling like everyone else's. **Taking no credit is a gift, not a gap.**

---

## 8. How disputes resolve

**Ask the laboratory question: how does a dispute in science get resolved?** Replication, published method, dated records for priority, **no adjudicator**, and nothing withdrawn from the record. **Aequitas already has all five.**

**Where the analogy breaks is the useful part: science can afford an unresolved dispute and an accounting system cannot.** A purchase clears or it does not, now.

**The answer is that most disputes never need deciding.**

| Dispute about | Resolves how | Verdict needed? |
|---|---|---|
| **The physical record** | **Arithmetic.** This is an *error*, and recomputation says whose. | No |
| **The weighting model** | **Nobody has to accept anyone else's model.** Each side re-computes the shared physical record through its own weights and decides for itself — *comparison, never conversion.* | **No** |
| **An estimate** | A **floor that improves**, not a finding. Better evidence supersedes it. | No |
| **Fraud** | A finding of fact, **made by the trust network**: its own research supersedes the false records. | **Yes** |

> **A transaction never waits on a shared verdict.** Two parties can price the same thing differently and still trade. **"Comparison, never conversion" was always the dispute-resolution mechanism; it had simply never been named as one.**

**Fraud is the one class needing a verdict — and science is not self-correcting about fraud either.** It answers with investigation and retraction by an institution. **In Aequitas the institution is the trust network**, which supersedes false records in its own books. Courts, small claims, contract law and ordinary social pressure continue to exist (Foundations §4.7), and per §2.6 how an implementer engages them is praxis.

---

## 9. Fraud, and what correction looks like

**Catching fraud is the trust network's task.** What it does on finding some is what it does on any other day.

> **The past transaction is not reversed. The network supersedes the false credit records with its own research, and the person may have to sell some of what they hold to get back within the gate.**

**Reversal would be wrong, not merely difficult.** The goods moved. The counterparty shed their property debit legitimately and was credited for work that really happened. **Unwinding the buyer's fraud would corrupt the seller's books to punish someone else's lie.**

**Three more rules govern the rest** (Foundations §4.7). **Finding the fraud is the network's ordinary work**, credited to whoever does it whatever the finding. **Correcting what the fraud caused is debit on the person who committed it**, including a legal system's time and materials where that system keeps its books in Aequitas. **A thing handed on keeps the seller's holding-time share of its creation cost**; only the material leaves with it. Who buys does not matter, and after a small fraud nothing need be sold. Essentials are untouched throughout.

**Two consequences worth knowing.** Consumption debit **cannot** be sold off, so someone who ate or burned what they took cannot trade their way out. **And there is no bankruptcy, because there is no creditor:** a debit is not a bill, and nobody collects it.

---

## 10. Membership: entry, and no exit

**Entry is onboarding** — the act of turning an estimate into a record. Voluntary, and usually to the joiner's advantage: a lifetime back-trace brings a lifetime of self-care credit with it.

**There is no matching act on the way out.**

> **Once records of a person exist they are never destroyed, only appended to — including after that person's death.**

**Ceasing to participate is always available.** The gift economy exists now, always has, and does not stop existing because an accounting system does. **Erasure is not available, and never was** — non-participants already carry an estimated position, so there is no not-in-the-books state to return to.

> **You can stop transacting. You cannot stop having existed.**

**Permanence is a requirement, not a policy.** Recalculation and back-tracing cannot run over deleted records. **A log that can be truncated is not a log.**

---

## 11. What is still open

**OP-10 — weighting-model governance. Who controls the cost model.**

Everything above supplies part of a **mechanism**: methods are published (§5), replication is the discipline (§2), and no adjudicator exists to capture (§8). **Whether that is sufficient is unproven, and OP-10 remains the top blocking problem in the project.**

> **⚠️ One prop was removed on 2026-08-24 and this section no longer leans on it.** It previously said *"rival-sector audit gives the correction an interested funder."* **Author ruling: that is a weak mechanism and it is withdrawn.** A rival's best move is not to fund your correction — it is to get **their own** constant set generously, which is cheaper and privately beneficial. **The equilibrium is mutual understatement, not mutual policing.** And it fails hardest on the ambient-stock and baseline constants, which have no rival at all. See Foundations §3.3a and Objections **OA3**.

### 🔴 Auditing cost constants — now explicitly a trust-network design problem

**Foundations §3.3a ruled on 2026-08-24 that *how* a cost constant gets audited is out of scope for Foundations and in scope for a network.** Whoever publishes a constant sets every figure in that sector, backwards through history (§3.3), and the pressure on it runs one way: **overstatements get corrected because everyone paying them wants that; understatements have nobody.**

**A network must be able to show its answer.** These five properties are conformance items **16a–16c** — not suggestions:

| # | Requirement |
|---|---|
| 1 | **Two unaffiliated replications** before a constant may re-weight history. |
| 2 | Every constant published with its **method, version, and uncertainty interval**. |
| 3 | Review triaged by **magnitude × concentration of beneficiary**, never magnitude alone. |
| 4 | **Membership composition is public** — a network concentrated in the sector it audits is captured by construction, and this makes that detectable rather than something anyone must police. |
| 5 | A public statement of **which constants have not been reviewed, and how old each reading is**. |

> **This is a requirement on the straw-man, and the straw-man does not yet meet it.** §3 lists eight verifications a network performs; **constant-auditing is a ninth and it has no design here.** Drafting one is the next piece of C2 work.

**And say the honest part: no network has demonstrated a working answer, because no network exists.** The five properties are what a design gets judged against, not evidence the problem is solved.

Three smaller items:

- **The pledge-reserve causation claim** — did *this* task cause *that* harm? Where a physical trace exists the trace decides. Where it does not, it is a contested finding of fact and routes to existing recourse, like fraud.
- **The verification-cost threshold.** `06-simulation/residual-unravelling/residual_unravelling.py` measures where the estimate-the-residual rule stops working: **past roughly 40% of a median unit's debit, darkness becomes stable again.** Privacy-preserving verification costs more than open verification, so **cheap verification is a precondition of coverage, not a nice-to-have.**
- **A merit monopoly can stop being meritorious.** Convergence toward a single network is expected (§4.8). The guard is publication plus replication, not competition — so **if the publication requirement ever weakens, the argument that a merit monopoly is benign weakens with it.**

---

## 12. Provenance

Every ruling in this document was settled on **2026-08-22**, most of them in a single session, and is folded into Foundations v0.17 with entries in `Aequitas_Foundations_CHANGELOG.md`. The reasoning — including a proposal that was built, stress-tested and retracted — is in `C2_information_capture.md` and `03-journal/2026-08-22.md`.

**The session began with an objection raised from outside the project**, by an AI agent on a public forum, against a claim this project had published. That is worth recording: **the trust-network design was largely settled by being argued with.**

---

## A network's own founding

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.7, on 2026-11-20. The words are unchanged.

##### A network's own founding is recorded like any pre-existing thing

**A network cannot be paid by an accounting that does not exist yet.** The network is created first, and **whether its founders take credit for creating it is the network's own decision.**

**This is not a special case.** It is the ordinary treatment of a thing that existed before the ledger: an estimated entry, made after the fact, open to being superseded when better records appear.

**A network may document its founding carefully, thinly, or not at all. All are permitted, and they differ in what they earn.** The founding record is the first thing about a network anyone can check, so it is a signal about all the rest. **Nobody has to forbid a bad founding record. It simply does not attract anyone.**

**Three things bound the damage anyway.** Founding credit is capped at wall-clock hours multiplied by the number of founders, which anyone with a calendar can check. It is publicly recorded, so a later network re-computes it. **And because credit is non-transferable and consumption is gated by ratio, over-crediting founders only lets them carry more consumption, bounded like everyone else's** (§5.5).

---

## A special interest can control what a network does

> Moved from `Aequitas_Foundations.md` version 0.81, section 2.3, on 2026-11-20. The words are unchanged.

###### A special interest can control what a network does

**The people who control a network decide what its fund releases and what its essential list holds. Aequitas does not prescribe who they are.** So a network can back research that some of its subscribers do not support. It can also leave out research that some of them want.

A network has 1,000,000 subscribers, and ρ = 0.330. One group controls it. 400,000 subscribers each pledge 1 hour a year to its research fund. *(Illustrative digits.)*

| What the network does | The result |
|---|---|
| It releases all 400,000 hours to research that many of the pledgers do not support | The researchers receive 400,000 h of backing, and may carry 0.330 × 400,000 = **132,000 h** more a year between them. The pledgers' budgets are spent, and nothing returns to them (§4.6) |
| It releases nothing to the research that 300,000 subscribers want | They can pledge to those researchers by name. At 1 hour each, that is 300,000 h of backing |
| It puts a kind of training that serves the group on its essential list | The learners and the teachers are credited, and nobody carries the hours |

**Three things limit this, and each one comes from how trust networks are built.**

| | |
|---|---|
| **Joining is voluntary** | A subscriber who does not accept what a network does can stop taking part, or can hold an account with another network (§4.1, §4.8). Nobody has to pledge to a network's fund (§4.6) |
| **Networks are many, and no network governs another** | A seller chooses which network a sale is recorded on (§4.0). Another network re-computes a claim through its own rules, so it does not take over credit that it does not recognise (§4.2) |
| **The rules are published** | A person can read a network's essential list before they join (§4.2), and a fund's criteria before they pledge (§4.6) |

> **⚠️ Each limit works only as far as a subscriber can leave.** A person who leaves a network leaves their life history with it (§4.7). §4.8 expects networks to merge toward one, and with fewer networks there are fewer to move to. The re-computing by another network depends on OP-22 (minimum audit disclosure), which is open. **The research that a controlled network is least likely to back is the research that would raise its own subscribers' debit**, such as a replication that finds a cost constant too low (§3.3a, OP-24 (understatement drift)).

---

## What a network could decide: research, under pledges or on the essential list

> Moved from `Aequitas_Foundations.md` version 0.81, section 2.3, on 2026-11-20. The words are unchanged.

###### Example 3: research, under pledges or on the essential list

**How research is supported is the network's decision too.** There are two ways. The first is a research fund, and a fund works by pledges (§4.6). The second is the essential list (below).

**A network holds a research fund as a bank holds the money for a prize or a grant.** People pledge hours to the fund. The network decides when the pledged hours are released to a project, under the criteria that it published before anybody pledged. The researchers who are named receive backing. Research that only a special interest wants is done in the same way, under the pledges of the people who want it.

A researcher works 1,000 hours in a year on a study of soil. *(Illustrative digits.)*

| The case | Credit | Backing |
|---|--:|--:|
| 200 people pledge 5 hours each to the network's research fund, and the network releases the 1,000 hours to this project | **0 h** | 1,000 h |
| 20 farmers who want the study pledge 50 hours each to the researcher by name | **0 h** | 1,000 h |
| Nobody pledges, and the network's essential list does not hold this kind of research | **0 h** | 0 h |
| The network's essential list holds this kind of research | **1,000 h** | — |

**In plain words: under a fund, research earns the backing that people pledged for it.** A pledger's budget is spent on the day of the pledge, whether the fund releases the hours or not (§4.6).

**A network can define a kind of research as essential, as it can for schooling.** It then credits the work in that field, and it needs no pledge fund for it. The researcher's 1,000 hours are credit, with no debit beside them. That is the lever of Example 2.

---

## What a network could decide: schooling on the essential list

> Moved from `Aequitas_Foundations.md` version 0.81, section 2.3, on 2026-11-20. The words are unchanged.

###### Example 2: schooling on the essential list

**A network decides what work is essential** (§4.2). It can put a kind of enrichment on that list. Schooling for young children is the likely case. The student is then credited for the hours of study, the teacher is credited for the hours of teaching, and those hours add no debit to anybody.

A teacher teaches a class of 25 children for a school day of 5 hours, in a network with `F` = 10 h/day. *(Illustrative digits.)*

| | Schooling is on the essential list | Schooling is not on it |
|---|--:|--:|
| Each child's credit for the day | 10 + 5 = **15 h** | **15 h** |
| The teacher's credit for the day | 10 + 5 = **15 h** | **15 h** |
| Debit for the teacher's 5 hours | **0 h**, on anybody | 5 ÷ 25 = **0.2 h** for each child, on whoever asked for the schooling (§4.5) |

**In plain words: with schooling on the list, the class adds 25 × 5 + 5 = 130 hours of credit for study and teaching that day, and 0 hours of debit.** What the school uses up stays with its members, as in any essential care (§4.5).

> **⚠️ This is the essential list used as a lever** (§4.2). A network can argue that any kind of enrichment is essential. The learner and the teacher are then both credited, with no debit beside the credit. Two adults who each claim 7 hours a day of teaching the other, and 7 hours of study, reach the 24 hours of IC-7. At ρ = 0.330 each may carry 0.330 × 14 × 365 = **1,686 hours** more a year. The check is the evidence rule for each entry on the list, and the network writes that rule.

---

## What a network could decide: study, under a rule that rests on accreditation

> Moved from `Aequitas_Foundations.md` version 0.81, section 2.3, on 2026-11-20. The words are unchanged.

###### Example 1: study, under a rule that rests on accreditation

**Accreditation** is a system that checks schools, and recognises the ones whose teaching and degrees are sound. It exists today for universities, for schools and for trades.

**A network can write its rule for study on it:** a student's hours are credited when an accreditor on the network's published list recognises the school. Under that rule a person cannot open a school, invent degrees, and have its students credited. No accreditor on the list recognises that school, so the rule is not met.

Four people each work 1,000 hours in a year, in a network with that rule. *(Illustrative digits.)*

| The person | What shows that the work is real and wanted | Credit | Backing |
|---|---|--:|--:|
| A student at a school that an accreditor recognises | The accreditation, and the school's record of attendance | **1,000 h** | — |
| A student at a school that no accreditor recognises | Nothing | **0 h** | — |
| A mower who works for a city | The residents who consented to the city's services (§4.6) | **1,000 h** | — |
| A mower on public verges under a pledge, with no receiver | The pledge shows that people wanted the work. Nobody received it | **0 h** | 1,000 h |

**In plain words: credited work meets a rule that the network published.** For a service, the rule needs a receiver who asked. For study in this network, the rule needs an accreditor. The pledged mower's work is a service with no receiver, so the hours earn the backing and no credit (§4.6).

**Which accreditors a network accepts is its published rule** (§2.6, §4.2). Where no accreditor exists, a network writes a different evidence rule for study, or it credits none.

> **⚠️ Accreditation can be captured, and it has been.** In the United States the accreditor [ACICS](https://en.wikipedia.org/wiki/Accrediting_Council_for_Independent_Colleges_and_Schools) recognised Corinthian Colleges, which collapsed in 2015, and ITT Technical Institute, which closed in 2016. The Department of Education ended its recognition of ACICS in 2022. There are also [accreditation mills](https://en.wikipedia.org/wiki/Accreditation_mill), which recognise schools with no authority to do so. **A network that names an accreditor in its rule takes on that accreditor's faults.** A student's hours are credit with no debit beside them: at ρ = 0.330, 1,000 credited hours of study add 330 hours a year to what the student may carry. The defences are the three that guard the list of always-credited activities, above.

---

## Where the credit for self-care lands

> Moved from `Aequitas_Foundations.md` version 0.81, section 4.5, on 2026-11-20. The words are unchanged.

#### The floor is where self-care credit lands

**§2.3 states it: self-continuance is an activity a network may recognise as work, and time spent on recognised work credits at the ordinary rate.** This section is what a network does with that.

**It is verified by proof of life** (§4.2), which is the strongest evidence there is and costs almost nothing to check.

**Its size is a network choice with a bound at each end, not a free dial.** Which activities count, and how many hours each takes, is set by each network (§5.5.1). **The value must be high enough that essentials stay affordable and low enough that the consumption gate still rations what is genuinely short.** Generosity here is product differentiation rather than a rule anyone imposes, **and it cannot be exported**, because a counterparty re-computes what stands behind it through its own model (§4.2).
