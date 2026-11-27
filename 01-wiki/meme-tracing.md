---
title: Meme tracing
summary: Ideas are traced as they spread so originators are recognised without anyone being excluded from using them; the recognition is feedback and never credit.
type: mechanism
ids: []
status: provisional
edges:
  - {rel: depends_on, to: enrichment}
  - {rel: depends_on, to: cost-not-price}
  - {rel: depends_on, to: derived-ledger}
  - {rel: open_under, to: OP-6}
  - {rel: source, to: "Foundations §4.5"}
  - {rel: source, to: "Foundations §4.6"}
  - {rel: source, to: "Overview v0.40 §5"}
---
# Meme Tracing

> **Version:** 0.2
> **Date:** 2026-11-19

> Feedback-weighted recognition of idea originators as ideas replicate and spread — recognising creators without ever suppressing usage. No patents, no exclusion.

## What it is

An application of feedback ([pledge-and-signal](pledge-and-signal.md)) to ideas. Making or teaching an idea is [enrichment](enrichment.md), and its hours are ordinary credit. Recognition of the originator is feedback, and it is never credit. When an idea, technique, design, or work propagates, recognition flows back along the propagation path to whoever originated it.

The critical property: **attribution without exclusion.** Nothing about tracing an idea's origin prevents anyone from using it. There is no license, no royalty, no injunction — only a record of provenance that has recognition back.

## Why it works this way

Intellectual property exists because, under capitalism, the only way to reward a creator is to let them charge for access — which requires excluding non-payers. That exclusion is pure deadweight loss: it makes a non-rival good artificially rival.

Aequitas doesn't need it. Since [cost-not-price](cost-not-price.md) means copying an idea costs only the material of copying, and since recognition reaches creators as feedback and pledges, with no transfer of credit, the reward and the exclusion come apart cleanly. **This is one of the strongest and most publicly legible consequences of the theory.**

## Who games this

- **Origination laundering** — claiming or purchasing first-record status on an idea that was already circulating.
- **Provenance gaming** — structuring derivative works so recognition routes through you rather than past you.
- **Attribution chains of unbounded depth** — every idea derives from prior ideas. Where does tracing stop? Without a principled answer this either terminates arbitrarily (unjust) or diffuses to nothing (useless).

## Depends on

- [enrichment](enrichment.md)
- [derived-ledger](derived-ledger.md) — provenance links in the event record

## Consequences

- No patent system, no copyright enforcement

## Open questions

- OP-6 — enrichment mechanics
- Depth and termination of attribution chains *(unaddressed)*
- Interaction with C1 event schema: provenance links must be a first-class field

---
*Status: provisional*
*Source: `00-strategy/Aequitas_Foundations.md` §2.3 (enrichment), §4.5 (no patents; attribution by recognition), §4.6 (feedback is not credit)*
