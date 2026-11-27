---
title: Energy accounting (Technocracy Inc.)
summary: Technocracy Inc.'s non-transferable energy certificates, the nearest failed relative of Aequitas; it died as an organisation with a leader, which is the historical case for A8.
type: lineage
ids: []
status: settled
edges:
  - {rel: related, to: field-record}
  - {rel: source, to: 02-research/Technocracy_energy-accounting.md}
  - {rel: source, to: "Foundations §6.5"}
---
# Energy Accounting (Technocracy Inc.)

> **Version:** 0.1
> **Date:** 2026-09-16

> The nearest thing to Aequitas that has ever been seriously attempted: replace the price system with accounting in **joules**, distributed as non-transferable, expiring energy certificates. It collapsed. **Read the autopsy before writing the whitepaper.**

## What they proposed

Technocracy Incorporated (Howard Scott, Technical Alliance 1919 → Technocracy Inc. 1933) held that value derives from the physical energy expended in production, measured in BTU or joules.

Mechanism:
- Value = energy expended in production.
- Citizens receive **energy certificates** entitling them to a share of output.
- Certificates are **non-transferable** — cannot be traded or given away.
- Certificates **expire** (typically after two years) to prevent hoarding.
- Governance by scientists and engineers, not politicians.

## Overlap with Aequitas — this is uncomfortably close

| Technocracy | Aequitas |
|---|---|
| Value = energy expended | [material-flow-value](material-flow-value.md) — matter *and* energy |
| Non-transferable certificates | [non-fungibility](non-fungibility.md) — goes further; credit isn't spendable at all |
| Replace the price system | [cost-not-price](cost-not-price.md) |
| Expiry to prevent hoarding | Not needed — nothing accumulates to hoard |
| Rule by technical experts | **Explicitly rejected** — [protocol-governance](protocol-governance.md) A8 |

## Why it failed, and what each failure teaches

1. **It became an organization with a leader.** Factional splits, Scott's personal credibility problems, a badly received 1933 national radio address. The movement's fate tracked one man's reputation. → **This is precisely what A8 exists to prevent**, and it's the historical evidence for A8. Cite it.
2. **Elitism.** Critics found it dismissive of democracy — rule by engineers. → Aequitas must be relentless that it changes the *economic* nature of institutions and keeps democratic ones intact. [service-credit](service-credit.md)'s OP-1 is where this risk lives now.
3. **Failed predictions.** It forecast imminent capitalist collapse; collapse didn't come, and credibility went with it. → **Never make Aequitas's case contingent on a crisis.** Adoption must be individually rational under normal conditions — which is exactly what [onboarding-incentive](onboarding-incentive.md) is for.
4. **One-dimensional value.** Energy alone cannot distinguish a joule spent curing someone from a joule spent burning a field. → Aequitas's multi-dimensional flows plus [retroactive-reweighting](retroactive-reweighting.md) address this, but it means Aequitas is *harder to compute*, not easier. Be honest about that trade.

## The uncomfortable question

Technocracy had a simpler system, real popular attention, and organized funding, and it still died. **What does Aequitas have that it didn't?** The defensible answers: A8 (no capturable organization), the [verification-ladder](verification-ladder.md) (it works at Level 1 with no infrastructure), [onboarding-incentive](onboarding-incentive.md) (individually rational without collapse), and computers. That list should be written down and defended, not assumed.

## Sources

- Bourne, [*A non-conforming technocratic dream: Howard Scott's technocracy movement*](https://www.tandfonline.com/doi/full/10.1080/17449359.2024.2343657), *Management & Organizational History* 19:2, 2024 — best scholarly source
- MIT working paper, [*From Technocracy to Net Energy Analysis: Engineers, Economists and Recurring Energy Theories of Value*](https://dspace.mit.edu/bitstream/handle/1721.1/2023/SWP-1353-09057784.pdf) — open access; traces the method's survival as EROI
- [The Technocracy Movement and Howard Scott](https://mises.org/mises-wire/technocracy-movement-and-howard-scott) — Mises Institute; **hostile source, read as such**
- Notes: `../00-strategy/GLOSSARY.md#src-technocracy-energy-accounting`

## Related

- [calculation-in-kind](calculation-in-kind.md) — the intellectual parent

---
*Status: reference — external history. Treat as a cautionary case, not a precedent.*

---

## Electricity, worked through

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.2b, on 2026-11-20. The words are unchanged.

> **Electricity, worked through — and it needs no rule of its own.** Electricity looks like the hard case and is not. **A generating company buys fuel, holds it, and burns it.** Line 1 puts the emission on the company, and §3.5 makes that its members' debit, divided by the hours each worked. **The consumer never held the fuel, so no emission reaches them.**
>
> **Terms used here.** A **grid** is the wired network joining several generators to many consumers. A **base load** is the steady demand a plant runs continuously to meet. **Dispatch** is starting or stopping a plant to follow demand through the day.
>
> **What a kilowatt-hour has, then.** The same thing every other output has: **the labour and materials the process consumed, read against its own output** (§3.8). **How many engineer-hours per kilowatt-hour delivered. How many driver-hours brought coal to the plant.** The fuel's combustion is not in that figure, because combustion is consumption debit and §3.2 makes consumption debit permanent on whoever caused it.
>
> **Capital is not in it either.** A reactor's construction cost sits on the asset and is shared among its holders by how long each held it (§4.5). **It never divides into the kilowatt-hours.** This is the barn and the beef, in a power station.
>
> #### An example, with the numbers
>
> A generating company runs **nuclear for its base load, wind to augment it, and gas turbines that start and stop as demand moves.** In one year it employs **200 people at 2,000 hours each** and delivers **4 TWh**. It burns gas releasing **1,000,000 tonnes** of CO₂. *(All digits illustrative.)*
>
> | | | Who holds it |
> |---|--:|---|
> | Total staff hours | 400,000 h | — |
> | **What a kilowatt-hour has** | 400,000 ÷ 4×10⁹ = **0.0001 h/kWh** | **The consumer**, with the kWh |
> | A household drawing 300 kWh a month | **0.03 h** | The household |
> | The year's combustion, at 0.05 h/kg | **50,000,000 h** | **The company, permanently** |
> | Each member's share, 1 ÷ 200 | **250,000 h** | Each of the 200 (§3.5) |
>
> **In plain words: the household's electricity is nearly free in the ledger, and the coal-burner's staff are ruined by it.** That is the intended result and not a defect. **A company burning fossil fuel today moves that cost onto everybody else; here it cannot, so it has it.**
>
> **Two things follow, and neither needs a rule.**
>
> - **A fossil generator becomes hard to staff and a clean one easy.** Nobody has to forbid coal. **The people who would have to run the plant have what it emits.**
> - **The cushion is pledges, and it is the ordinary one.** A community that wants power pledges toward it, which backs the generator's members, permanently (§4.6, §4.5). **A generator society will not pledge for is a generator society will not staff.**
>
> **Transmission losses stay with the generator and the network operator**, and now trivially so: that power was never handed to anyone, and the fuel that made it was theirs. **Worked: at a 7% loss, generators burn fuel for `300 ÷ 0.93 =` 323 kWh so that 300 kWh arrives. The 23 kWh difference is theirs.**
>
> **What this rules out.** A physical emission may not be attributed by a **commercial supply agreement**. An agreement is a paper claim, not matter or energy, and A1 (materialism of cost) says paper claims never appear on any ledger. **A record of CO₂ must come from a measurement of CO₂.**
>
> **⚠️ What it costs, stated rather than buried.** A consumer's own ledger no longer moves when they shift a load from peak to overnight, **so the accounting has stopped supplying a demand-shaping signal.** It has not disappeared: the generator has the debit and builds storage and renewables, and communities pledge for clean generation (§4.6). **But demand-shaping is now a signals-and-pledges question rather than an accounting one, and this document does not claim otherwise.** Registered.
