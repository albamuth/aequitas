---
title: Consumption debit
summary: Debit for matter or energy used up, burned or released; it stays permanently on whoever caused it, never moves with a thing, and its weight floats with the current cost of remediation.
type: mechanism
ids: [§3.2, §3.6]
status: settled
edges:
  - {rel: depends_on, to: material-flow-value}
  - {rel: depends_on, to: no-externalities}
  - {rel: depends_on, to: retroactive-reweighting}
  - {rel: implies, to: debit-tolerance}
  - {rel: implies, to: onboarding-incentive}
  - {rel: implies, to: permanence-and-death}
  - {rel: constrained_by, to: IC-4}
  - {rel: open_under, to: OP-25}
  - {rel: source, to: "Foundations §2.2"}
  - {rel: source, to: "Foundations §3.2"}
  - {rel: source, to: "Foundations §3.10"}
---
# Consumption Debit

> **Version:** 0.1
> **Date:** 2026-09-16

> Debit for matter and energy you consumed or degraded rather than hold. It is a *permanent-history* term: locked into the record forever and never discharged — but its **weight floats**.

## What it is

Food eaten, fuel burned, road surface worn, atmosphere polluted. Nothing is left to hand on, so there is no transfer that could release it.

The permanence is real but not as punishing as it first sounds, because of [retroactive-reweighting](retroactive-reweighting.md): what a past tonne of CO₂ *costs* is the current cost of undoing it. Get better at capture and every historical emission in the world weighs less.

So: **the event is immutable, the weight is live.**

## Why it works this way

If consumption debit could be discharged by transfer, everyone would hand their burned fuel to a shell entity and the accounting would be a fiction within a year. Permanence is what makes [no-externalities](no-externalities.md) enforceable.

Making the *weight* float rather than the event is what keeps permanence from being merely punitive. It also aligns the incentive correctly: you cannot undo your emission, but you can fund the science that makes it cheaper to undo — which lowers your own past burden and everyone else's simultaneously. That is unusually good incentive design and worth highlighting in public writing.

## Depends on

- [material-flow-value](material-flow-value.md)
- [no-externalities](no-externalities.md)
- [retroactive-reweighting](retroactive-reweighting.md)

## Consequences

- [debit-tolerance](debit-tolerance.md) — a permanent-history term with no floor would make existence itself insolvent; the floor prevents that by crediting each lived day at the network's published floor durations
- [onboarding-incentive](onboarding-incentive.md)

## Open questions

- Does consumption debit interact with death/inheritance? A permanent record on a closed account has no obvious handling. *Unspecified.*
- OP-4 — debit tolerance formula

---
*Status: settled*
*Source: `00-strategy/Aequitas_Foundations.md` §3.2*
