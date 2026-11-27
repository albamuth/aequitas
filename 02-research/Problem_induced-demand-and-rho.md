# Induced demand and the debit tolerance

**Version:** 0.2
**Type:** research note (an analysis of the author's claim, with one table from data already in the project, and a proposal for one simulation)
**Author(s):** project note
**Retrieved:** 2026-11-23
**Read:** Foundations 0.80 whole; the author's reply of 2026-11-23; `06-simulation/stable-band/stable_band.py`, `gate.py`, `labour_supply_sweep.py`; BLS Consumer Expenditure Survey 2023, Table 1101 (quintiles of income before taxes), in `06-simulation/data/cex/`
**Local copy:** the table is in `06-simulation/data/cex/cu-income-quintiles-before-taxes-2023.xlsx` (main checkout only; the data folder is never committed)

## Terms used here

| Term | What it means |
|---|---|
| **ρ** ("rho"), the debit tolerance | The multiplier in the gate `D ≤ ρ·(C + P)` (Foundations §3.0) |
| **ρ\*** | The highest ρ at which the gate still rations: above it, the gate admits more than the economy can make, and shortage is decided at the point of handing over (Foundations §5.5.3) |
| **Allowance** | What a person may still carry under the gate, `ρ·(C + P) − D` |
| **Want** | How much a person asks for in a year, before the gate acts |
| **Engel's law** | As income rises, the share spent on food falls, though the amount spent on food still rises ([Engel's law](https://en.wikipedia.org/wiki/Engel%27s_law)) |
| **Induced demand** | In transport research, the finding that new road space fills with new traffic ([induced demand](https://en.wikipedia.org/wiki/Induced_demand)) |

## The author's claim, 2026-11-23

1. The debate on ρ assumed that a high ρ lets people buy out the goods and causes shortages.
2. People do not raise every kind of consumption in step with what they may carry. Food rises a little. New kinds of spending start: luxury goods, hobbies, materials to start a business, home improvement, entertainment, travel. In the top two fifths, eating out becomes a habit, so service workers have more work.
3. The median-lifestyle sums were made to show that the floor plus a modest amount of work carries the consumption of the middle fifth, and more. **ρ was not meant to hold everybody at or below the middle fifth.**
4. **Unused allowance gets spent.** Most people would not leave it unused, and other people will make products, services and enrichment for it to be spent on. This is what induced demand means here: more allowance is like more lanes on a highway, and the lanes fill.
5. **The spending goes to human work.** Aequitas has no rents, stocks or other financial instruments, so consumption goes to tangible things that take other people's time to make.
6. **Removing the need to work is the purpose of the floor.** Many people want to work. A ρ high enough that nobody is forced to work lets them do the work they love. Aequitas is designed to reject the idea that people must be kept near hardship to make them work.

> **Author ruling, 2026-11-23.** Simulations focus on ρ = 1.0, and try different values of the floor `F`.

## What the simulations assume

| What | How the runs model it | Where |
|---|---|---|
| A person's want | Drawn once, and fixed. Spread: lognormal, σ = 0.45, median 1,380 h/yr. Tilted a little toward people who work more, by an exponent of 0.25 | `stable_band.py` lines 133–136 |
| What the gate admits | The smaller of the want and the allowance | `gate.py` line 111 |
| What the economy can make | Fixed at 85% of all wants, at the US method | `stable_band.py` line 97 |
| Hours worked | Drawn once: 6 h a day on average. `labour_supply_sweep.py` moves this by hand. **No run makes it respond to demand** | `stable_band.py` line 130 |

**So no run lets a higher ρ make anybody want more.** A person who may carry 4,380 hours asks for the same amount as when they could carry 1,205. **The shortage in the runs comes from the capacity input, which is set below today's wants.** It does not come from people filling their allowance.

**The spread of wants already holds today's gap between the fifths.** The top fifth of a lognormal with σ = 0.45 has a mean of about 1.9 times its median. In the table below, the top fifth of US households spends 2.05 times what the middle fifth spends.

## What the data says about Engel's law

**Average yearly spending per household, 2023, US dollars.** Middle fifth against top fifth of income. Insurance, pensions and cash given away are taken out, because a financial claim is not matter or energy (Foundations A1, §3.1).

| Category | Middle fifth | Top fifth | Top ÷ middle |
|---|--:|--:|--:|
| Gasoline | 2,505 | 3,447 | **1.38** |
| Utilities | 4,521 | 6,415 | **1.42** |
| Food at home | 5,756 | 9,198 | **1.60** |
| Healthcare | 5,753 | 9,633 | **1.67** |
| Shelter | 13,843 | 27,226 | 1.97 |
| **All material spending** | **57,706** | **118,048** | **2.05** |
| Apparel | 1,640 | 3,888 | 2.37 |
| Food away from home | 3,234 | 7,797 | 2.41 |
| Furnishings | 2,043 | 4,957 | 2.43 |
| Vehicle purchases | 4,828 | 12,214 | 2.53 |
| Household operations | 1,537 | 4,051 | 2.64 |
| Entertainment | 2,718 | 7,898 | 2.91 |
| Public transport, including flights | 755 | 2,802 | **3.71** |
| Education | 1,079 | 4,766 | **4.42** |

**In plain words: Engel's law holds.** Fuel, utilities, food at home and healthcare rise more slowly than total spending. Flights, schooling, entertainment and eating out rise faster.

**Two limits on the table.**

- **A top-fifth household is larger.** It has 3.2 people against 2.5. Per person, all material spending is 1.60 times the middle, and food at home is 1.25 times.
- **Dollars are not hours.** A dollar of a service carries more hours of work than a dollar of a good. The 1,380 h/yr anchor turns spending into hours with one intensity per industry (Foundations §3.5). This table has not been turned into hours.
- **Shelter includes mortgage interest**, which is a financial flow and not matter or energy. It was not taken out, so the shelter row reads high for owners, and owners are 87% of the top fifth against 62% of the middle.

**Where the top fifth's extra spending goes.** The gap is 118,048 − 57,706 = **60,342 dollars**. Shelter takes 22% of it. Vehicles, furnishings, apparel and food at home take 26%. Eating out, household services, schooling, transport services and healthcare take 28%.

## What the claim gets right

1. **ρ is not a cap at the middle fifth.** Foundations §5.5.3 says a ρ above ρ\* is the intended state where the economy can deliver it. ρ\* is the point at which the gate's promise meets what the economy can make. It says nothing about where any one person should sit.
2. **The runs leave out two real effects.** The mix of wants does not change as the allowance rises. And work does not rise when demand rises. Both are in the data and in the theory, and no run has them.
3. **The mix matters for the physical limit.** In `labour_supply_sweep.py`, at 42 hours a week, the energy-and-materials envelope binds first: 56,505 units against 65,026 from hours worked. A unit of a service takes more hours and less energy than a unit of a good. A mix that moves toward services moves the binding limit from energy toward hours.
4. **The restaurant sector the claim needs is ordinary in size.** 1,000 people who eat out 3 times a week need 3,000 meals a week. At 0.75 hours of work a meal, that is 2,250 hours a week. At a 30-hour week it is **75 workers, or 7.5% of the town**, and the 75 eat out too. *(The 0.75 h a meal is illustrative.)*
5. **Induced demand supports the claim that allowance gets used.** In US cities, the distance driven rises about one for one with new lane-kilometres ([Duranton and Turner, 2011](https://www.aeaweb.org/articles?id=10.1257/aer.101.6.2616); not opened this session). If the analogy holds, a larger allowance fills.
6. **Two main reasons to leave allowance unused are gone.** In a money economy people save for old age and for emergencies, and they leave money to their children. In Aequitas the floor is credited for life, and credit is never inherited (Foundations §4.8). So a person has less reason to leave allowance unused than a person in a money economy has to save. *(This is an argument. No study measures it.)*

## What the claim leaves open

**1. The lanes fill, and in the road case the traffic jams come back.** Duranton and Turner found that new lanes do not reduce congestion, because new traffic fills them. The parallel risk is that allowance fills and queues come back. **The claim needs the analogy to break at one point: new demand must call new work into being, where new traffic does not call new road into being.** The cash-transfer research below measures this.

**2. Each hour of service is an hour that somebody chooses to work.** The 75 restaurant workers above are 7.5% of the town, which is not a burden. The open question is whether 75 people want that work when nobody needs it to live. The studies below give the first evidence.

**3. Many of the new kinds of spending use a lot of energy.** Flights, vehicles and building materials are in the fast-rising rows above. Energy footprints across income groups rise almost as fast as spending, and transport fuel and holiday travel rise faster ([Oswald, Owen and Steinberger, 2020](https://doi.org/10.1038/s41560-020-0579-8); *not opened this session, and the exact figures are not quoted for that reason*). **So the move to services frees less energy than the mix alone suggests.**

**4. Luxury demand competes with essentials for hours and energy, not for bread.** A rich household does not buy more bread. **But a cook in a restaurant is a cook who is not in a care home, and the fuel for a flight is fuel that does not heat a house.** What keeps workers in essential sectors is pledges (§4.6), because no wage pulls them there (A5). **At ρ = 1.0 the protection of essentials rests on pledges and on the essential list, not on the gate** (point 5).

**5. At ρ = 1.0 the current runs give the gate almost nothing to ration.** Arithmetic on the published edges of Foundations §5.5.3, at the US method, with wants fixed as the runs fix them:

| | At ρ = 1.0 |
|---|---|
| Lowest floor that carries the broad essentials basket, 826–965 h a year | `F` = 2.26 – 2.64 h/day |
| Lowest floor that carries the narrow basket, 516–655 h a year | `F` = 1.41 – 1.79 h/day |
| Highest floor at which the gate still rations | about `F` = 2.0 h/day, because ρ\*(2) = 1.017 |

**In plain words: at ρ = 1.0 and the US method, no floor both carries the broad basket and leaves the gate rationing.** The narrow basket fits between about 1.8 and 2.0 h/day. At every higher floor the gate admits nearly every want, and the 15% shortfall in those runs is settled where things are handed over. **So at ρ = 1.0 the question moves from the gate to two things the runs hold fixed: how much work people choose to do, and how much the economy can make.** At the German or Japanese method the same runs have no shortfall to settle (§5.5.3).

**6. Unused allowance is still available later.** The gate is cumulative (Foundations §5.5.6). At `F` = 10 and ρ = 1.0, a person at 40 who lived on the floor and consumed a median life has 1.0 × 146,000 − 55,200 = **90,800 h** unused. If most people spend as they go, as the author expects, this does no harm. A sudden shared change in wants could draw on many people's unused allowance at once. **No transfer in the research below was large enough to test this.**

## What free money does: the research

**What nine notes written on 2026-11-23 found.** Each note says what was opened and what was not.

| Study | Who got what | Work | Output, prices, other | Note |
|---|---|---|---|---|
| **Kenya**, GiveDirectly, Egger et al. 2022 | USD 1,000 once, 75% of a year's spending, to a third of households. 16% of local GDP in the peak year | Recipients' hours rose a little, not significantly | **Local multiplier 2.5**: each dollar became 2.5 dollars of local spending. **Prices +0.1%** on average, under 1% at the peak. Little new investment and few new firms: the output came from idle capacity | [Egger](Egger_kenya-cash-transfer-general-equilibrium.md) |
| **Alaska** dividend, Jones and Marinescu 2022 | About $1,495 per person a year, to everyone, since 1982. 7.25% of labour income | **Employment +0.1 points, not significant.** Part-time work +1.8 points. Hours −0.8 a week (p = 0.08) | The authors infer that local spending offset about 83% of the expected fall in work. They do not observe it directly | [Jones and Marinescu](Jones_Marinescu_alaska-permanent-fund-labour.md) |
| **Cherokee** casino payments, Akee et al. 2010 | About $6,000 per adult a year, since 1996. A quarter to a third of household income | No change in parents' work | Children of previously poor families: **+1.1 years of school by age 21**, minor arrests at 16–17 down 22% | [Akee](Akee_cherokee-casino-transfers.md) |
| **OpenResearch**, Vivalt et al. | $1,000 a month for 3 years, about 40% of household income. A sample of people, not a whole town | **−1.3 h a week, about 4–5%.** Employment −4.2 points. Partners cut work too | The extra time went mostly to leisure. Childcare, study and job search did not rise. Business starts near zero | [Vivalt](Vivalt_openresearch-guaranteed-income-employment.md) |
| **Finland** 2017–18 | €560 a month to 2,000 unemployed people | +6.6 days of work in 2018 (8.6%). Part of it may come from a benefit reform | Wellbeing rose (second-hand) | [Finland and Stockton](Finland_Stockton_basic-income-pilots.md) |
| **Stockton** SEED | $500 a month, about 100 people | Full-time work 28% → 40%, against 32% → 37% for controls | Small sample, no significance test | [Finland and Stockton](Finland_Stockton_basic-income-pilots.md) |
| **US income experiments**, 1968–82 | A guarantee up to 1.5 times the poverty line, cut back as earnings rose | **Hours: husbands −5%, wives −21%, single mothers −13%** | The payment fell with earnings. The floor does not | [NIT and Mincome](History_nit-experiments-and-mincome.md) |
| **Mincome**, Dauphin 1974–79 | About 38% of median family income. The whole town was eligible | Participation −11.3 points, most among young and single-parent households | 83% of 322 participants' comments show no sign of cutting work. Teenagers stayed in school | [NIT and Mincome](History_nit-experiments-and-mincome.md) |
| **Seven trials**, Banerjee et al. 2017 | 4% to 20% of household consumption | **No change: −0.3 points, not significant** | — | [Banerjee](Banerjee_cash-transfers-and-work.md) |
| **Lottery winners**, Sweden, US, Massachusetts | Large lump sums | US: −52 cents of earnings per dollar of yearly unearned income, less per dollar above $1M. **Massachusetts, prizes about 3.7 times earnings: hours −14% to −30%** | Some winners leave work. Most do not | [Lottery](Lottery_winners-labour-supply.md) |
| **Prices where supply is short**, Mexico and Philippines | 7% to 15% of village income | — | Remote Mexican villages: food +1.5%. Philippines: **eggs and fish +6% to 8%, supply did not grow, and stunting in children of households that got nothing rose from 32% to 43%** | [Cunha and Filmer](Cunha_Filmer_cash-transfer-price-effects.md) |

**What the research says, in four lines.**

1. **People keep working.** Small transfers change nothing. Large ones cut hours by a few percent, up to about a third. Lottery winners with prizes of about 3.7 times their earnings kept 70% to 86% of their hours.
2. **Spending makes work where there is slack.** In Kenya one dollar became 2.5 dollars of local spending, and prices rose 0.1%, because shops and workers had idle time. In Alaska jobs did not fall.
3. **Where supply cannot grow, the people outside lose.** In the Philippines, eggs and fish rose 6% to 8%, and more children were stunted in households that got nothing. Aequitas has no price to rise, so the same shock would be a queue, and whoever is last in it loses.
4. **The extra time went mostly to leisure**, in the one study that measured time use. Care, study and business starts did not rise. Mincome and the Cherokee payments show more schooling for the young.

**For the author's claim:** lines 1 and 2, and the schooling results. **Against it:** lines 3 and 4. **And no study comes near the Aequitas floor.** At ρ = 1.0 and `F` = 10 the floor balances 2.6 times a median life. The largest regular payment above is 40% of household income.

**What does not transfer, in both directions.** In a money economy, work also buys savings, security and status, so a transfer removes only part of the reason to work. **The Aequitas floor gives security for life**, which may cut work by more than a 3-year pilot did. **But each hour worked in Aequitas also adds an hour of pledge budget, the say over what gets made** (§4.6). No study tests that motive.

## What a run at ρ = 1.0 would need

**The question.** At ρ = 1.0, for floors from 2 to 14 h/day, does the economy make what people want, when wants follow the allowance and work follows demand? Where it does not, which sector runs short, and are essentials met?

**Why the floor is the dial at ρ = 1.0.** The floor alone balances `F × 365` hours of debit a year.

| `F` | What the floor alone balances at ρ = 1.0 | Against a median US life, 1,380 h |
|--:|--:|--:|
| 2 h/day | 730 h | 0.53× |
| 3.78 h/day | 1,380 h | **1.00×**, the break-even |
| 6 h/day | 2,190 h | 1.59× |
| 10 h/day | 3,650 h | 2.64× |
| 14 h/day | 5,110 h | 3.70× |

| Part | What it does |
|---|---|
| **Wants that follow the allowance** | A person whose allowance reaches the level of the next fifth takes that fifth's mix, by category. US: CE 2023 Table 1101, per person. Germany: Eurostat HBS, `06-simulation/data/hbs/hbs_str_t223.tsv` |
| **Hours and energy per category** | The intensities behind the 1,380 h/yr anchor, by industry |
| **Two ceilings** | Energy and materials, fixed. Hours worked, from work hours only, never the floor (the guard in `labour_supply_sweep.py`) |
| **Work that responds, in two parts** | **(a) `m`, the hours of work a person gives up per hour of allowance above their want.** Swept 0, 0.2, 0.35, 0.5, from the lottery and pilot studies above. **(b) `k`, the share of unmet demand in a sector that new work meets.** Swept 0, 0.5, 0.83, 1.0, where 0.83 is the Alaska offset. Capped by deployable hours, the Q1B band of Foundations §3.5. **Neither fixed** |
| **Report, for each floor** | Wants, output, shortfall by sector, share of the broad essentials basket met, which ceiling binds, and unused allowance at age 40 |

**Declared outcome, which can fail.** At `F` = 10 and the German method, output meets wants when `k` is large enough to cover what `m` takes away. **My call: at `m` = 0.35 and `k` = 0.83 it does not, at either method.** Kenya's multiplier came from idle capacity, and a floor at 2.6 times a median life uses that up.

**The request, filed 2026-11-24 as `sr-20261124-at-rho-1-0-sweep-f-2-3-78-6-10-14-at-the-us-`, not pinned:**

> At rho = 1.0, sweep F = 2, 3.78, 6, 10, 14 at the US and German methods, on the stable_band_kappa.py population with demand tied to 1,380 h/yr. Change two things. (1) Wants follow allowance: a person whose allowance reaches the next fifth's level takes that fifth's mix and size by category, from CE 2023 Table 1101 per person (US) and Eurostat hbs_str_t223 (Germany), with hours and energy per category from the 1,380 anchor intensities. (2) Work responds: each person gives up m hours of work per hour of allowance above their want, m = 0, 0.2, 0.35, 0.5; and new work meets a share k of each sector's unmet demand, k = 0, 0.5, 0.83, 1.0, capped by the Q1B deployable band. Two ceilings: energy and materials fixed; hours from work only, never F. Report per F, m and k: wants, output, shortfall by sector, share of the broad essentials basket met, which ceiling binds, unused allowance at age 40. Declared outcome: at F = 10, German method, m = 0.35, k = 0.83, output falls short of wants. My call: it does.

**Who games it.** A person who leaves allowance unused for decades and draws it at once. A network that sets a high floor to attract subscribers (§5.5.5).
