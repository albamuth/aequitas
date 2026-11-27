# span-reading-cost — RESULTS

## 1. The question
> Write out two conforming networks' published span rules and correction procedures under Foundations 4.4, then count how many distinct objects a seller must read to decline one of them on its span rule, against the one number they read to decline on F. Report the ratio.
> (`sr-20260924-write-out-two-conforming-networks-published-`, from coywolf c75923)

## 2. Outcomes declared before running
Convention: an **object** is one published item with its own identity that can differ between conforming networks. The seller follows every reference an object makes. The span rule is the start.

| # | Declared outcome | Kind |
|---|---|---|
| L1 | **Level.** The floor, the fewest objects a conforming network can publish by packing Foundations 4.4's clauses tightly, is **2** (rule with its evidence list, and one procedure page). If the floor is 1, the "costs more" concession is false. | size of a number |
| L2 | **Level.** Each written network needs **4 or more** objects. Fewer than 4 means the written networks are not richer than the floor. | size of a number |
| C1 | **Change.** The network with the lower floor (B, F=2) does not need fewer objects than A for any reason in Foundations. | difference |
| C2 | **Reading F alone is 1 object on both networks.** | fixed by request |

## 3. The numbers
| | Network A (F=10, rho=1.2) | Network B (F=2, rho=1.0) | Floor (Foundations 4.4 only) |
|---|--:|--:|--:|
| Objects to read, span rule | **6** | **4** | **2** |
| Objects to read to decline on F | 1 | 1 | 1 |
| **Ratio, span objects over F** | **6.0** | **4.0** | **2.0** |
| Span objects plus F and rho (needed to know which way a span pays) | 8 | 6 | 4 |
| Ratio over F and rho (2 objects) | 4.0 | 3.0 | 2.0 |
| Words in the span objects | 179 | 110 | not written |

The six objects of A: span rule, evidence table, register of accepted record types, who may raise a correction, status while open, append rule. The four of B: span rule, evidence page, correction page, panel list.

**Spread:** the ratio runs from 2.0 (floor) to 6.0 (A as written). There are no repeats because nothing is random. The spread comes from how a network packs its rules, which is the network's choice.

L1 held (floor is 2). L2 held (6 and 4). C1: B has fewer objects than A (4 against 6), and that is because B packed its prose onto pages and not because Foundations asks less of it. C2 held.

## 4. What this does not show
1. **The count comes from prose I wrote.** A and B were written by the same author in one night. Another author splits the same clauses into more or fewer objects. A check whose result is set by the checker is not an instrument (brief 4b). The one number that does not depend on my writing is the floor, 2, and it is a count of Foundations' own clauses.
2. **An object is not a unit of effort.** One object may be 4 words (F) or a 60-word table. Words are shown (179 and 110 against a 2-digit number) but a word count is also set by my prose. It does not price reading in minutes, and no reader was timed.
3. **It does not show that sellers do not read.** The request's concession is that comparing prose costs more than comparing 10 against 2. This run says only how many separate things there are to open, not how many sellers would bother.
4. **It does not test coywolf's claim about the publisher.** Whether bundling reprices every figure carrying the same name is a market claim. Nothing here has a market in it.
5. **"Decline on F" counted 1 by request.** To know which way F pays the filer, a seller also needs rho (break-even rho x F = 3.78, Foundations 4.4). With rho the F side is 2 objects and the ratios fall to 3.0 to 4.0 for the written networks.
6. **Foundations 4.4 itself** (the 3.78 break-even and the earliest-date rule) is read once for every network and is not counted. Counting it would add 1 object to both sides of the span count and not to F.

## 5. Command and seed
`python 06-simulation/span-reading-cost/span_reading_cost.py` from the repo root. No seed (deterministic). Self-tests run first and stop the run if any fail.
