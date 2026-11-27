---
title: Onboarding incentive
summary: Joining replaces an assigned cohort estimate with a real record; most people's footprint is below their cohort average and their estimated credit is unusable until they join, so joining pays.
type: mechanism
ids: [§4.8]
status: provisional
edges:
  - {rel: depends_on, to: statistical-coverage}
  - {rel: depends_on, to: verification-ladder}
  - {rel: depends_on, to: estimation-engine}
  - {rel: implies, to: honest-advantage}
  - {rel: open_under, to: OP-3}
  - {rel: open_under, to: OP-14}
  - {rel: open_under, to: OP-22}
  - {rel: tested_by, to: 06-simulation/scenario-suite/RESULTS.md}
  - {rel: source, to: "Foundations §4.4"}
  - {rel: source, to: "Foundations §4.8"}
  - {rel: source, to: "Overview §5"}
---
# Onboarding Incentive

> **Version:** 0.1
> **Date:** 2026-09-16

> Joining Aequitas is the act of **replacing an assigned cohort estimate with your real record** — and because most people's true footprint is below their cohort average while their contribution is already described and waiting, joining is individually rational.

## What it is

A new account starts at a global average and progressively resolves toward granular truth as the holder supplies facts: location, age, sex/gender, ethnicity, job category, property owned, past employment, economic history.

Two forces make joining attractive:

1. **Your assigned debit usually falls.** Cohort averages are dragged up by the highest consumers; the median person sits below the mean.
2. **Your estimated credit is unrealized until you join.** Under A7 (v0.2) credit is estimated for everyone and issuable **retroactively** — so a lifetime of real contribution is already in the books, waiting to be substantiated ([statistical-coverage](statistical-coverage.md)).

**The v0.2 amendment inverted this pitch.** It used to be *"you have been assigned a debt"* — a weak offer, and a false picture besides, since it recorded people's consumption while ignoring their production. It is now *"here is what you have contributed and what it cost; join and make it yours."*

## Why it works this way

This is **the growth mechanism**. Aequitas does not need legislation, a treaty, or a critical mass to begin — it needs individuals for whom joining is locally, immediately worth it.

Note the elegance: the same mechanism that makes coverage universal (assigning averages to non-participants) is what creates the incentive to stop being a non-participant. It is genuinely fecund in the technical sense.

## Who games this

**Selective disclosure.** If you supply only the facts that lower your assigned debit and withhold the ones that raise it, onboarding becomes a debit-laundering tool. The resolution process must be adversarial or attested, not self-reported — which links it straight back to [verification-ladder](verification-ladder.md).

This is not a minor patch. A convergence process driven by voluntary self-report has a systematic downward bias, and at scale that bias *is* inflation by another name.

## The MVP

The "try it" account: answer questions about yourself and watch your assigned debit sharpen from the global average down to something specific to your location, age, work, and holdings. It demonstrates the estimation engine, the onboarding incentive, and the honesty of the accounting at once — and it is fun.

*Currently deferred to post-whitepaper (needs a web layer).*

## Depends on

- [statistical-coverage](statistical-coverage.md)
- [verification-ladder](verification-ladder.md)

## Consequences

- [debit-tolerance](debit-tolerance.md) — what a new account can take on while it resolves

## Open questions

- OP-3 — the estimation engine
- Selective-disclosure bias *(unresolved)*

---
*Status: provisional*
*Source: `00-strategy/Aequitas_Foundations.md` §4.4 (the lifetime reconstruction), §4.8 (joining)*
