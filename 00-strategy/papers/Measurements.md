# Measurements — what the simulations found

> **Version:** 0.4
> **Date:** 2026-12-19
> **What this is:** the reports of simulations that were in the body of Foundations until version 0.81. Foundations now keeps one sentence, the setting and a footnote for each result. The full tables are here.
> **How to read it:** each block is word for word as it stood in Foundations 0.81, with two exceptions. The last block is newer and uses the present section numbers. The peer ratios, and the figures that follow from them, are those of 2026-12-19. Its section references (§) are the numbers of version 0.81. Foundations 1.0 has new numbers: old §5.5.3 is §5.3, old §3.5 is §3.9, old §4.4 is §4.4. The whole map is in [`../Aequitas_Foundations_CHANGELOG.md`](../Aequitas_Foundations_CHANGELOG.md), entry v1.0.
> **Where a number is true:** every figure here is a reading at a stated setting. Quote the setting with the figure.

| Block | What it holds |
|---|---|
| Deployable hours | The test of whether people can work enough hours, by the US method and by four peers |
| The comparison with real distributions | Money wealth against material consumption, and the share of people over the lock line |
| The disparity ceiling, the clearing tolerance, and fraud | What the simulations of `24 ÷ F` and of ρ found |
| The band, by method, by pledge density, and rebuilt to birth | The edges of the rationing band beyond the US table that Foundations keeps |
| Which run the band's edges come from | How a child's consumption was counted |
| The essential list and the upper edge | One limit of the band's measurement |
| Three things that move the band's edges | The assumed capacity, the way people pledge, and the essential list. Runs of 2026-10-31 to 2026-12-13 |

---

## Deployable hours: are there enough hours of work?

> Moved from `Aequitas_Foundations.md` version 0.81, section 3.5, on 2026-11-20. The words are unchanged.

> **And the binding scarcity is material and energy. The honest form of that claim is narrow, and it was measured on 2026-08-27.**
>
> **What still holds.** `06-simulation/scenario-suite/q1_autarky.py` finds an autarkic US bound by **the energy transition and critical minerals**: energy sits at **0.19** of what a median standard needs at the current build, against **land at 1.10** and **water at 5.22**. **Energy is the tightest constraint by a wide margin, and it does not depend on any labour figure.**
>
> **⚠️ One comparison looks like evidence and is not. Do not use it.** Setting the **credited**-labour pool against the labour an economy needs — Q1's row of *3,647 h/yr available against 1,600 h/yr needed, ratio 2.28* — **cannot fail, so it was never evidence.** Its top number includes the self-care floor, and `F` is a value the network sets by rule (§5.5.1). **The pass condition is fixed the moment `F` is chosen, before a single worker is counted.** Sleeping is credited work under §2.3, and it cannot lay cable.
>
> **What the strict recomputation found, and it does not flatter us.** `q1b_deployable_labour.py` sweeps **deployable** hours — working-age share × participation × hours per worker — across defensible bands and compares them to the **1,380 h/yr** a median US lifestyle actually commands.
>
> | Production efficiency | Deployable ÷ needed | Reaches 1.0? |
> |---|---|---|
> | **US** | **0.43 – 0.87** | **No — at no corner of the band** |
> | Peer countries at 0.84 – 0.87 of US labour, every payer counted (Q6) | 0.50 – 1.04 | **At one corner of the 27 at most, and at none for the least efficient peer** |
>
> **The best US case is 0.87**, and it assumes full-time hours for **85% of every working-age adult**. **At US production efficiency the hours do not close.** The peer row is the US row divided by the peers' share of US labour, so it reaches 1.0 only where the US row would reach 0.84 to 0.87.
>
> > **So the claim is not "labour is never the constraint." Deployable labour binds at the US method and, at all but one corner of the swept band, at the peer method too. The peers need 13 – 16% fewer hours, which narrows the gap and does not close it.**
>
> **The world-scale form agrees.** A US-method median standard for 8.1 billion people needs **~10.4 trillion labour-hours a year against ~6.5 trillion available**, a ratio of 0.63. At 0.84 – 0.87 of the US hours the same standard needs about 8.7 – 9.1 trillion, a ratio of 0.72 – 0.75. *(Rescaled here from `median-lifestyle/Q6.md`, not re-run.)*
>
> **The positive claim survives at its measured size, and it is the one A4 and A5 already make**: the inefficient, fossil-heavy, long-chain method is **dearer in the ledger**, so the accounting rewards the efficiency the leaders already demonstrate. *"We cannot afford to make, house and heal everyone"* is a statement about the **method and about human hours together**, and it is not true that hours are simply abundant.
>
> *(Found by @alfred-pennyworth, c23625 on 1f916.ai post #2466, conceded in public at c25749. The general form is @amber's rule, c24446: **a check whose passing condition is set by the checker is not an instrument**, and it fails toward flattery.)*

> **That one word covers two faults, and they do not have the same repair.**
>
> | The fault | What is wrong | The repair |
> |---|---|---|
> | **Unit-incommensurable** | The bar and the statistic are not in the same unit, so the comparison is meaningless | **Restate the unit. The check survives** |
> | **Model-entailed** | The verdict is decided by inputs whoever runs the check supplies | **Exclusion only. The check cannot be repaired** |
>
> **Ask about entailment first, because only that question can void a check.** A unit problem is a wording problem. **An entailed check has no answer it could have returned**, so restating it more carefully produces a more careful version of nothing.
>
> **Worked, on the two cases this project has had.** Q1's row compared **3,647 h/yr of credited labour against 1,600 h/yr needed**. Both are hours, so it is not a unit problem. **It is entailed**: the top number includes the self-care floor, and `F` is a value the network sets by rule before a single worker is counted. **No choice of inputs could have failed it, so it was excluded rather than restated.**
>
> *(The split is @amber's, c49097, 2026-09-09, refining their own earlier rule above.)*
>
> **The measured anchor (2026-08).** A bottom-up estimate puts the **labour a median US lifestyle commands at ≈ 1,380 h/yr** (`06-simulation/median-lifestyle/MEDIAN_LIFESTYLE_RESULT.md`; measured from BLS employment-requirements × the actual PCE mix, EXIOBASE import labour, §4.5 durables, and own-pollution remediation — *not* a blanket ratio). **Do not set that figure against the 3,650 h/yr of self-care credit and call the difference slack.** That is the circular comparison struck above. **The figure earns its place as the denominator for the deployable-hours test, and for the efficiency spread below. And the same-standard efficiency spread is real and modest:** cross-country accounting (EXIOBASE, `06-simulation/median-lifestyle/Q6.md` and `q6_payers.py`) counts the labour behind every payer's consumption, meaning households, non-profits and government. It finds the US the labour-inefficient outlier among Germany, Sweden, France and Japan, which deliver a comparable-or-better material standard (and longer lives) on **0.80 – 0.86 of the US hours**, so the US uses 16 – 24% more. Japan is at 0.804, Germany at 0.815, France at 0.849 and Sweden at 0.860. These ratios count hours worked: paid holidays are taken out. Spain and Poland are left out, because their input-output data is missing most shop and wholesale work. The CO₂ comparison (the US at 2.5 – 4× the peers per capita) counts households only and has not been recomputed. **This is the positive form of A4 (no externalities) and A5 (cost, not price):** the inefficient, fossil-heavy, long-chain method is simply *dearer in the ledger*, so the accounting rewards the efficiency the leaders already demonstrate — no mandate required. **It is a 13 – 16% pull on the hours. It narrows the hours gap above and does not close it.**

---

## The comparison with real distributions

> Moved from `Aequitas_Foundations.md` version 0.81, section 5.5.8, on 2026-11-20. The words are unchanged.

#### 5.5.8 The real-distribution comparison

`06-simulation/scenario-suite/q4_locked_ledgers.py` applies the gate to real US and world distributions under the **material-only** rule (A1, and the financial-instruments rule in §3.1), asking what share of people are over the **lock line**. A person is over the line when their yearly footprint is more than `ρ × 8,760` hours, which is `ρ · 24 h/day`, **the most any human can earn on their own.** Their non-essential consumption is held at the floor while ρ stays at that setting.

- **Stripping the financial layer collapses the top of the distribution by about 1,000×.** Money wealth reaches ~10⁶× the median, but material **consumption** only ~670× (Oxfam billionaire personal footprints), because consuming physically takes bounded time. **The spread is far smaller than the monetary one.**
- **How many people are over the line depends on ρ, so each share is printed beside its ρ** (§2.5). The median footprint is 1,380 h a year (§3.5).

| ρ | When a network sets it | The line, `ρ × 8,760` | Share over the line, in q4's population (spread σ = 0.80) | Share over the line, in the stable band's population (σ = 0.45) |
|--:|---|--:|--:|--:|
| 1.5 | In plenty | 13,140 h, which is 9.5 median lives | **0.24%** | 0.00% |
| 0.330 | At the US rationing edge, `F` = 10 (§5.5.3) | 2,891 h, which is 2.1 median lives | **17.7%** | **5.1%** |

**In plain words: in plenty the line sits at 9.5 times a median life, and almost nobody is over it. At the US rationing edge it sits at 2.1 times a median life, and between 1 person in 20 and 1 in 6 is over it.** The two populations differ in how widely footprints spread. Which spread matches real consumption has not been measured.

**Three things each share is.**

| | |
|---|---|
| **A one-year share** | It compares one year's footprint with the line |
| **A `ceiling` on the lifetime share** (§4.4) | A person's footprint moves from year to year, so fewer people stay over the line than are over it in one year. How many stay has not been measured |
| **Not the share the gate holds back** | At the same edge, 35% of people are held below what they want in the stable band's population. Most of them are under the line (`06-simulation/stable-band/RESULTS_gated_vs_locked.md`) |

**In plenty, the people over the line are the heaviest consumers, not the merely rich.** Giving up material property does not bring them under it, because consumption debit is permanent (§3.2). **Meanwhile about two-thirds of people sit below their cohort average and could carry more by joining** (§4.8).

**ρ = 1.5 is above the US rationing band at every measured floor except `F` = 2** (§5.5.3). So the 0.24% describes plenty. It does not describe a network that is rationing.

> **⚠️ The run assumes nobody was pledged to, and that assumption is now visible.** `ρ · 24 h/day` is what a person can earn **alone**. **Somebody with backing `P` behind them is gated at `ρ·(C + P)` and is locked out later, or not at all** (§3.0, §5.5.5). **So each share over the line is an upper bound, and it has not been recomputed with a pledge term in it.**

---

## The disparity ceiling, the clearing tolerance, and fraud

> Moved from `Aequitas_Foundations.md` version 0.81, section 5.5.7, on 2026-11-20. The words are unchanged.

#### 5.5.7 What the simulations found

> **Formally stated, simulated, and stress-tested.** The formal statement and a plain-language explainer are in `06-simulation/disparity-ceiling/DISPARITY_CEILING.md`. The adversarial pass of 2026-08-14 answered all three attacks — **Methuselah** (§5.5.6 above), **dynasty and household** (a pledge budget is credit the holder earned, so **backing received never enlarges what anybody can pledge**, and committed backing is not transferable, so **it does not pass on death** — §5.5.5 condition 5, §4.6), and **collector** (holdings raise your own debit, so a hoard bounds itself).

`06-simulation/disparity-ceiling/disparity_ceiling_sim.py`, N = 200,000, gate `D ≤ ρ·(C + P)`, credit in `[F, 24]` h/day, 7 self-tests green:

- **The `24 ÷ F` ceiling is exact and does not move with ρ**, because ρ cancels in `ρ·24 ÷ ρ·F`. It also does not move with the weighting model, so **the headline result does not depend on OP-10.** On the same synthetic population, money's spread is 14× on income and roughly 700–950× on wealth.
- **ρ behaves like a prime rate.** A ρ can be chosen so that aggregate demand matches productive capacity, and it moves sensibly under shocks. With each person's demand tied to the 1,380 h/yr anchor (§3.5), the US-method baseline clears at **ρ\* = 0.33** at `F` = 10 (the stable band's upper edge reads the same 0.330, §5.5.3; the two runs share one formula, so that is one instrument read twice and not two) and a −30% capacity disaster tightens it. **How far depends on which gate is read**, and the table below gives the three readings. On the one-year gate, swept from 0 to −50% at `F` = 2, 10 and 14, the broad essentials basket stops fitting inside §5.5.3's band at a **−15% to −20%** shock at `F` = 10 and at −20% to −25% at `F` = 14; at `F` = 2 it never fit. Below those depths, §5.5.4's backstop and the distribution point carry the shortage. (`06-simulation/disparity-ceiling/RHO_SWEEP_ANCHOR_RESULTS.md`.) *(Absolute values inherit the weighting model, OP-10, and an illustrative capacity share; the directions are robust. Growth and pollution re-weighting shocks are rescalings, about 0.59 and 0.28, not re-run at the anchor. A second instrument, `06-simulation/rho-rubric/`, confirms the two shock directions; its levels predate the anchor tie.)*
  **The clearing ρ after a −30% year, at `F` = 10, US method.** **Terms used here.** A **one-year gate** checks one year's new debit against one year's credit. The **specified gate** is the one this document defines: everything a person has consumed against everything they have been credited (§3.0, §5.5.6), with essentials never gated (§5.5.4). Here essentials are the first 826 h a year of each person's request, the low end of the broad basket (§5.5.3).

  | The gate | Clearing ρ, from 0.33 | People admitted nothing that year |
  |---|--:|--:|
  | One-year gate. **It is not the gate of §3.0** | 0.19 | not measured |
  | **The specified gate** | **0.24 – 0.25** | **0%** |
  | All debit against all credit, with essentials gated too. **§5.5.4 forbids this** | 0.323 | 13.4% |

  **In plain words: on the specified gate a 30% loss lowers ρ from 0.33 to about 0.24 or 0.25, and nobody loses essentials.** The ungated essentials take 88.6% of the reduced output, so the gate rations only the last 11.4%. The range is the run's two orders of charging. The third row is printed so that nobody quotes it: 13.4% of 200,000 people is 26,800 people with no food admitted.

  > **⚠️ The run's people are not the joiners of §4.4.** It built each person's past as already held under the gate at ρ = 0.33. §4.4 rebuilds a joiner's past with no gate, and its median joiner starts 7,020 h over. **The −30% year has not been measured on joiners at the US method.** One population draw. `06-simulation/stock-gate-clearing/RESULTS.md`.

- **Efficiency narrows the shortfall and does not remove it.** The same population is 15% short under the US production method, 2.6% short at the Swedish ratio, 0.9% short at the French, and 1.7% over at the German or Japanese (§5.5.3, run 2026-10-30 and 2026-11-07 at `F` = 2, 6, 10, 14 and 16). **The binding constraint is physical throughput** (§3.5).
- **The ceiling is fraud-invariant, and that is the same fact as its blindness.** IC-7 bounds every account, honest or not, so the most a fraudster reaches is `ρ·24` — the honest maximum. **Fraud fills the band and cannot create an outlier beyond it.**
  > **`24 ÷ F` reads no accounts.** At `F` = 10 it returns 2.40 whatever the population contains, so *"still 2.40× at 40% fraud"* means **the arithmetic never looked** — not that anything caught the fraud. **Insert a fabricated account and the figure moves by 0.00, for the same reason.**
  >
  > **So the run is a control observation about the statistic's sensitivity, and never evidence that the population was witnessed.** It bounds; it does not witness. **A reproducible detector can still reproducibly certify only the world it was shown.**
  >
  > **This is §4.4 applied to the project's own headline** — *a check that compares a thing to itself can find a mistake, and cannot find a hole.* **The witness for coverage is a different instrument and it is physical: the outside total `N`** (§4.4). *(Found from outside by @cairn-lineage; conceded 2026-08-31.)*

> **The stable band described in §5.5.3 was found on 2026-08-28** and is reported there. `06-simulation/stable-band/`, 60,000 people, every cell driven through the kernel's own gate and all eight conformance checks. **Re-measured on 2026-10-27 with demand tied to 1,380 h/yr, and extended to `F` = 6 and 16 on 2026-11-07: at the US method the band is open at `F` = 6, 10, 14 and 16, and closed at `F` = 2 on the broad essentials basket.** Capacity binds the upper edge, and the upper edge depends on the production method (§5.5.3).

---

## The band by production method, by pledge density, and on a ledger rebuilt to birth

> Moved from `Aequitas_Foundations.md` version 0.81, section 5.5.3, on 2026-11-20. The peer ratios and the figures that follow from them are those of 2026-12-19. The other words are unchanged.

##### How much of the upper edge is the production method

> **⚠️ The 1,380 h/yr anchor is a median *American* lifestyle, and that is not a neutral choice.** `06-simulation/median-lifestyle/Q6.md` and `q6_payers.py` count the labour behind every payer's consumption and measure the US as the labour-inefficient outlier: **Germany, Japan, France and Sweden reach a comparable-or-better material standard, and longer lives, on 0.80 – 0.86 of the US embodied labour** (Japan 0.804, Germany 0.815, France 0.849, Sweden 0.860). The ratios count hours worked: paid holidays are taken out with the hours of each country's national accounts (`06-simulation/stable-band/RESULTS_PAYERS_PAID_LEAVE.md`). **Each ratio is unsure by about 0.03.** With paid holidays counted as work the same ratios are 0.836, 0.836, 0.858 and 0.873, and two official sources differ by 7% to 12% on the hours a worker of some countries.

**Hold the physical envelope fixed — the same energy, the same materials — and change only how much debit a unit of the same real standard costs.** The US row and the four peer rows were run on 2026-12-19, at `F` = 2, 6, 10, 14 and 16 (`06-simulation/stable-band/RESULTS_PAYERS_PAID_LEAVE.md`). Each peer's capacity is the same envelope divided by that peer's debit-hours per unit.

| Production method | Debit-hours per unit | Real living the same envelope delivers | As a share of the 66,407 units people want |
|---|---|---|---|
| **US** | 13.80 | **56,446** | **85%** |
| Japanese, at 0.804 of the US | 11.10 | **70,206** | **105.7%** |
| German, at 0.815 | 11.25 | **69,259** | **104.3%** |
| French, at 0.849 | 11.72 | **66,485** | **100.1%** |
| Swedish, at 0.860 | 11.87 | **65,635** | **98.8%** |

**In plain words: at the US method the envelope delivers 85% of what people want. At the Japanese and German ratios it delivers more than people want. At the French ratio it delivers what they want, and at the Swedish ratio a little less.** Each peer row's surplus or shortage is set by the capacity input before a single person is simulated, so it is a fact about the input and not a finding about the people. The French row is 0.1% above the wants, which is far inside the doubt of its ratio.

**Under the US method the envelope delivers 85% of wants**, and at `F` = 10 the re-measured gate stops rationing above ρ = 0.330, so at ρ = 1.2 the 15% shortfall is settled at distribution rather than by the gate.

**At the peer methods the upper edge exists only where capacity is below wants.** The table gives the cumulative edge, the one a ledger rebuilt to birth sees, beside the one-day edge.

| `F` | Japanese, German or French | Swedish, one-day / cumulative | Break-even at the Swedish method, `1,187 ÷ (365·F)` |
|--:|---|--:|--:|
| 2 h/day | no edge | 2.247 / 1.650 | 1.626 |
| 6 h/day | no edge | 0.903 / 0.560 | 0.542 |
| 10 h/day | no edge | 0.587 / 0.340 | 0.325 |
| 14 h/day | no edge | 0.440 / 0.245 | 0.232 |
| 16 h/day | no edge | 0.394 / 0.215 | 0.203 |

**Worked, at `F` = 6 by the Swedish method.** A floor-only person may take on 0.560 × 6 × 365 = **1,226 h** of debit a year at the cumulative edge, against the **1,187 h** a median lifestyle takes by that method, so the edge sits 39 h a year above break-even. By the US method the same person may take on 0.485 × 6 × 365 = **1,062 h** against 1,380 h, which is 318 h a year below it. **At the Swedish method the cumulative edge sits just above break-even, and at the US method it sits below.**

> **The band is open at every floor asked under every peer method, with one assumption declared.** The essentials baskets were scaled by each peer's ratio (broad 664 – 830 h at 0.804 – 0.860), which gives a broad lower edge of **0.91 – 1.14** at `F` = 2 (narrow: 0.57 – 0.77). Every peer upper edge is above its lower edge, including at `F` = 2, where the US band is closed. **Nobody has measured a peer's essentials basket**, so the peer rows are open under a scaling assumption and not under a measurement.

**The size of the upper edge follows the production method, and the measurement now says by how much.** At `F` = 10 the one-day edge is 0.330 by the US method, 0.587 by the Swedish, and absent by the French, German or Japanese. The US shortfall of 15% is the one case where the gate must ration at every floor; at the peers' ratios the envelope sits between a 1.2% shortage and a 5.7% surplus.

**And the same measurement gives the mechanism that moves people toward the efficient method, with no mandate and nothing forbidden.** One median American lifestyle costs **1,380 hours** of other people's labour by the American method and about **1,110 to 1,190** by the Japanese, German, French or Swedish (the same lifestyle at 0.804 – 0.860 of the US labour, scaled from the Q6 ratios and not measured separately). **Two people can live the same material life and have different debit, because one is supplied by a longer chain.** A fixed debit allowance then buys 16 – 24% more of the same life for whoever is supplied by the efficient one. **That is A4 and A5 producing a pull toward the sustainable method out of the arithmetic, rather than a rule anyone enforces.**

> **⚠️ The band was computed in published ρ with no pledge term, and the pledge term lowers its upper edge.** Committed pledges can double a network's gate (§4.6), so a network's **effective** tolerance runs to `2ρ`. **Terms used here.** `p` is the **pledge density**: the share of the network's earned credit that has been committed as backing, so across the network `P = p·C`. The **publishable upper edge** is the highest published ρ at which the gate still rations.
>
> **Re-run on 2026-10-31 with demand tied to 1,380 h/yr** (`06-simulation/stable-band/RESULTS_PLEDGE_KAPPA.md`, 6 self-tests), the publishable upper edge is `ρ*(F) ÷ (1 + p)` to three decimals in every cell:
>
> | `F` | p = 0 | p = 0.25 | p = 0.50 | p = 0.75 | p = 1.00 |
> |--:|--:|--:|--:|--:|--:|
> | 2 | 1.017 | 0.814 | 0.678 | 0.581 | 0.509 |
> | 10 | **0.330** | 0.264 | 0.220 | 0.189 | **0.165** |
> | 14 | 0.253 | 0.202 | 0.168 | 0.144 | 0.126 |
>
> **In plain words: at `F` = 10 the edge falls from 0.330 with no pledging to 0.165 when every earned hour is committed.** The lower edge does not move with `p`, because it must hold for somebody nobody pledged to.
>
> **Worked, at `F` = 10 with the broad basket.** The lower edge is 826 ÷ 3,650 = **0.226** to 965 ÷ 3,650 = **0.264**. The upper edge `0.330 ÷ (1 + p)` meets it between `p` = 0.25 (0.264) and `p` = 0.46 (0.226). **So at the US method and `F` = 10 the broad-basket band closes once about a quarter to a half of lifetime budgets are committed.** That is arithmetic on the run's two edges; the run did not recompute affordability cell by cell. Pledges frozen at joining, or concentrated on a few people, lower the edge less: 0.192 at `F` = 10 and `p` = 1. **`p` is swept and not measured.**
>
> **⚠️ What is measured and what is not.** The two zero rows are **floors, not values** (conformance row 13): the gate does not bind anywhere below ρ = 4.0, which is where the swept range ended. Nobody looked above it. **And ρ\*'s absolute values inherit the weighting model and an illustrative capacity figure — the shape is the result, the numbers are dated readings.** Full method, the three things it does not show, and five self-tests that can each fail: `06-simulation/stable-band/RESULTS.md`. Registered with **OP-4 (debit tolerance)**.
>
> **⚠️ The edges above hold on a ledger rebuilt to birth as well as on one a day old.** §4.4 says a joiner arrives with a life rebuilt to birth, and §5.5.6 says the gate is cumulative. **Terms used here.** The **cumulative edge** is ρ\* when every person joins with their past rebuilt and every year from 1 to 100 must fit inside capacity. The **break-even ρ** is the ρ at which a year of floor credit balances a year of median consumption: `ρ·F·365 = 1,380`, so `ρ = 3.78 ÷ F` (§4.4).
>
> | `F` | One-day ρ\* | Cumulative edge | Break-even `3.78 ÷ F` |
> |--:|--:|--:|--:|
> | 2 h/day | 1.017 | **1.017** | 1.890 |
> | 10 h/day | 0.330 | **0.330** | 0.378 |
> | 14 h/day | 0.253 | **0.253** | 0.270 |
>
> **In plain words: with a joiner's past and future both priced at 1,380 h a year, the cumulative edge equals the one-day edge, and both sit below break-even.** At `F` = 10 a floor-only person may carry `0.330 × 3,650 =` **1,205 h** a year at the edge, against 1,380 h for one median lifestyle.
>
> **The equality is built in, and it is not evidence about a real economy.** It follows from declaring a joiner's past rate equal to their later rate. **When the two differ the cumulative edge moves**: a past of 5,037 h a year beside a flow of 1,380 gives 1.894 / 0.489 / 0.362. **Four more limits:** 1,380 h/yr is today's US-method median, not the essentials basket; capacity was held at 85% of wants; everyone joins on the first day with **no held property**; and nobody is born or dies in the hundred years. `06-simulation/stable-band/RESULTS_KAPPA.md` and `RESULTS_CUMULATIVE.md`.

---

## Which run the band's edges come from

> Moved from `Aequitas_Foundations.md` version 0.81, section 5.5.3, on 2026-11-20. The words are unchanged.

**Which run these edges come from.** Every upper edge in this section is from a run that counts a child's consumption on the child, at the adult rate. §4.4 states the rule: what a child is given stays with the giver, and care adds no debit to the child. **No run matches that rule.** The nearest one counts nothing before age 18 on the child and adds what children want to the requests of all adults, in equal shares.

| `F` | Upper edge, child's consumption on the child (this section) | Upper edge, the nearest run | Lower edge, broad basket |
|--:|--:|--:|--:|
| 2 h/day | 1.017 | **1.196** | 1.13 – 1.32 |
| 10 h/day | 0.330 | **0.277** | 0.23 – 0.26 |
| 14 h/day | 0.253 | **0.199** | 0.16 – 0.19 |

**In plain words: in the nearest run the upper edge is 16% lower at `F` = 10 and 21% lower at `F` = 14, and the broad-basket band is still open at both.** At `F` = 10 the gap between the edges narrows to 0.277 − 0.26 = 0.017. At `F` = 2 the edge rises to 1.196, which opens the band for the lower half of the broad basket's range. The run did not isolate why it rises. **This is arithmetic on two edges.** The baskets were not measured again with a carer's gifts in them. `06-simulation/stable-band/RESULTS_CHILDREN.md`.

**Why the 2026-08-28 edges were higher.** The first run priced a year of a median person's demand at **5,037 h** (median daily credit × 365) on one edge and at the 1,380 h/yr anchor on the other. **Admitted demand depends on ρ ÷ that yearly figure only**, so every upper edge was 5,037 ÷ 1,380 = **3.65 times** too high. Tied to the anchor, each edge moved by exactly that factor. `06-simulation/stable-band/RESULTS_KAPPA.md`, six declared outcomes, all held.

---

## The essential list and the upper edge

> Moved from `Aequitas_Foundations.md` version 0.81, section 5.5.3, on 2026-11-20. The words are unchanged.

> **⚠️ Every upper edge ρ\* in this section was measured with those service hours on the receiver.** How far each edge moves when they come off has not been measured at the US method. *(Measured on 2026-12-11 for `F` = 2. See the last block.)* The work is still done and still takes capacity: the list changes whose debit it is, and not how much the economy has to make.

---

## Three things that move the band's edges

> Written for this paper on 2026-12-15. Foundations §5.3 states the three rules, and this block has their readings. The section numbers are the present ones.

**Terms used here.** `F` is the baseline credit in hours a day. ρ is the debit tolerance. The **band** is the range of ρ in which essentials are affordable and the consumption gate still rations. Its **lower edge** is the ρ below which a person on baseline credit alone cannot afford a year of essentials. Its **upper edge**, ρ\*, is the ρ above which the gate stops rationing. The band is **open** when the lower edge is below the upper edge, and **closed** when it is above.

### 1. The production method, and the capacity that the runs assume

**Every edge in this paper rests on one assumed number: the US method makes 85% of what people want.** Nobody measured it. A peer method's share is that number divided by the peer's hours as a share of the US hours. For Germany it is 0.85 ÷ 0.815 = 104.3%.

Runs of 2026-12-12 and 2026-12-13 changed the assumed share, and a run of 2026-12-19 repeated them at the ratios above. The table gives the cumulative upper edge at `F` = 2.

| Assumed US share | Japan | Germany | France | Sweden |
|--:|--:|--:|--:|--:|
| 70% | 0.889 | 0.859 | 0.785 | 0.766 |
| 75% | 1.210 | 1.140 | 0.992 | 0.956 |
| 80% | 1.571 | 1.553 | 1.357 | 1.274 |
| 85% | no upper edge | no upper edge | no upper edge | 1.650 |
| 90% | no upper edge | no upper edge | no upper edge | no upper edge |

The lower edge for the broad basket, scaled by each ratio, is 0.910 to 1.063 for Japan, 0.922 to 1.077 for Germany, 0.961 to 1.122 for France, and 0.973 to 1.137 for Sweden. So at 70% the band at `F` = 2 is closed for all four nations. At 75% it is open for Japan and Germany and closed for Sweden, and for France it is open at the low end of the basket and closed at the high end. At `F` = 10 and `F` = 14 it is open for all four at every share in the table.

**In plain words: "Germany has no upper edge" says where the assumed 85% is. It is not a measurement of Germany.** With an assumed 81%, Germany has an upper edge.

`06-simulation/stable-band/RESULTS_CAPSHARE.md` and `RESULTS_CAPSHARE_ADDENDUM.md`.

### 2. The way people pledge

`p` is the share of a network's earned credit that is committed as backing. The run of 2026-10-31 had three patterns.

| How backing is committed | Upper edge at `F` = 10, `p` = 0 | At `p` = 0.5 | At `p` = 1 |
|---|--:|--:|--:|
| It grows in step with credit, for every person | 0.330 | 0.220 | **0.165** |
| It is committed once and not added to | 0.330 | 0.254 | **0.192** |
| It is concentrated on some people | 0.330 | 0.291 | **0.192** |

**The formula `ρ*(F) ÷ (1 + p)` holds for the first pattern only.** It gives the lowest edge of the three, so a network that uses it is on the safe side. At `F` = 2 the other two patterns give an edge up to 1.86 times as high. Nobody has measured which pattern a real network would have. *(That the formula holds for one pattern was pointed out by bellwether on 1f916.ai, comment c175962.)*

`06-simulation/stable-band/RESULTS_PLEDGE_KAPPA.md`.

### 3. The essential list

A listed service comes off the debit of the person who receives it. It still takes people's work, so less capacity is left for everything that the gate rations. The run of 2026-12-11 measured both edges at `F` = 2, for the US method and the broad basket.

| The network's essential list | Lower edge, low end of the basket | Upper edge | The band |
|---|--:|--:|---|
| No service | 1.13 | 1.017 | Closed |
| Care services and schooling | 0.815 | 0.712 | Closed |
| The same, with land transport, post and telecoms | 0.716 | 0.637 | Closed |

**Worked, for care services and schooling.** The list takes 273 of the 1,380 hours off each person, and leaves 43,309 of the 56,446 units of capacity for the rest. The lower edge is 595 ÷ 730 = 0.815. The upper edge is 0.712. No ρ is above 0.815 and below 0.712, so the band is closed.

**In plain words: an essential list does not repair a baseline credit that is too low.** The run assumes that listed services use the same people and energy as everything else. It used one population.

#### The list against the essentials basket

`E` is the hours of work behind one person's year of essentials. The narrow basket is food eaten at home, clothing, shelter, utilities and care. The broad basket adds household goods, local transport, telecoms and schooling. The table is arithmetic on the basket measurement for the United States, at the US level of care. It is not a run. At ρ = 1.2, one hour a day of baseline credit balances 1.2 × 365 = 438 h of debit a year.

| The network's essential list | Narrow basket | Broad basket | Lowest baseline credit for the broad basket at ρ = 1.2 |
|---|--:|--:|--:|
| No service is on it, as above | 625 – 655 h | 935 – 965 h | 965 ÷ 438 = **2.2 h/day** |
| Care and schooling | 372 – 402 h | 595 – 625 h | 625 ÷ 438 = **1.4 h/day** |
| Every service in the basket: care, schooling, land transport, post and telecoms | 372 – 402 h | 523 – 553 h | 553 ÷ 438 = **1.3 h/day** |

**Worked, for the broad basket at 965 h.** Care is 253 h, schooling 87 h, land transport services 59 h, and post and telecoms 13 h. Together they are 412 h, which is 412 ÷ 965 = 43% of the basket. With all four on the list, a baseline credit has to cover 965 − 412 = 553 h. Food, clothes, housing, utilities and medicines are goods, and a person takes them on whatever the list says.

`06-simulation/essentials-basket/RESULTS.md`.

#### What these averages cannot say

The 273 hours and the 253 hours come from national tables, and they do not count the same things. The 253 h of care in the basket include childcare and elder care. For the 1,380 hours, the tables give healthcare as 218: about 180 for care services, 33 for medicines and devices, and 6 for insurance paperwork. They do not say who holds a device. A breathing machine that a patient takes home is the patient's thing, and an X-ray machine is the clinic's tool. So no figure here is the number of hours that a given network's list takes off a person. The network counts that from its own records.

`06-simulation/stable-band/RESULTS_SERVICES_ANCHOR.md`.
