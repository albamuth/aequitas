---
title: Non-fungibility
summary: Every credit, debit and pledge is a unique record of one event; credit cannot be transferred, lent or traded; backing from a pledge only rises and never changes hands; only debit moves, attached to a thing.
type: axiom
ids: [A3]
status: settled
edges:
  - {rel: depends_on, to: material-flow-value}
  - {rel: depends_on, to: derived-ledger}
  - {rel: depends_on, to: ellerman-responsibility}
  - {rel: implies, to: capitalism-cannot-function}
  - {rel: implies, to: property-debit}
  - {rel: implies, to: enrichment}
  - {rel: implies, to: books-never-balance}
  - {rel: implies, to: pledge-and-signal}
  - {rel: source, to: "Foundations §1"}
  - {rel: source, to: "Foundations §2.3"}
  - {rel: source, to: "Foundations §2.4"}
  - {rel: source, to: "Foundations §3.8"}
  - {rel: source, to: "Foundations §6.5"}
---
# Non-Fungibility

> **Version:** 0.4
> **Date:** 2026-11-20

> Every credit, every debit and every pledge is a unique, non-exchangeable record of a specific event. Credits cannot be transferred, traded, gambled, lent, or stolen. A pledge is a grant of backing, and it is not a transaction. Backing only rises, and it never changes hands. Only *debit* moves — and only by transferring the thing it is attached to.

## What it is

Axiom A3. A credit is not a coin. It is a sentence: *this person caused this flow, at this time, with these witnesses*. Sentences don't circulate.

Consequences of the asymmetry:

- **No lending at interest** — there is nothing to lend.
- **No theft of credit** — a stolen record is meaningless; it names someone else.
- **No speculation** — nothing has an exchange rate against anything.
- **Debit does move**, but only attached to a thing. Hand over the car, hand over its accumulated debit ([property-debit](property-debit.md)).
- **Backing does not move.** A [pledge](pledge-and-signal.md) is a grant of backing, drawn one hour for one hour from credit that the pledger earned. Backing that is awarded stays with the person. It cannot be taken back, reassigned, traded or lent, and a purchase takes nothing from it. A person has 30,000 h of backing and takes a thing that reads 500 h: their debit rises by 500 h, their backing stays 30,000 h, and the seller receives 0 h of it (Foundations §2.4).
- **A pledge is not a transaction.** It is not a record of goods, of a service, or of enrichment, and it moves no debit. A reward given for a pledge is a gift, and its debit stays with the giver.

## Why it works this way

Fungibility is what turns an accounting unit into a currency, and a currency into capital. The instant credits become interchangeable, they can be accumulated, lent, and rented — and [capitalism-cannot-function](capitalism-cannot-function.md) stops being true.

This is also why Aequitas is **not a token or a blockchain**. Both assume fungible transferable units. Aequitas is an accounting system over an [event log](derived-ledger.md).

**Feedback is the case to watch.** An hour of [enrichment](enrichment.md) is ordinary credit, at one hour for one hour. Feedback on it, such as likes and applause, was never credit, so it cannot convert into credit (Foundations §4.6). A rule that let feedback create credit would make a currency by the back door.

## Depends on

- [material-flow-value](material-flow-value.md)
- [derived-ledger](derived-ledger.md)

## Consequences

- [capitalism-cannot-function](capitalism-cannot-function.md)
- [property-debit](property-debit.md) — the one thing that *does* transfer
- [enrichment](enrichment.md) — non-convertibility is the same principle applied to social value

## Open questions

- OP-8 — exactly where the enrichment firewall sits

## Contrast

- [energy-accounting](energy-accounting.md) — Technocracy's energy certificates *were* fungible and spendable, just non-transferable and expiring. Aequitas goes further: credit is not spendable at all.

---
*Status: settled*
*Source: `00-strategy/Aequitas_Foundations.md` A3*
