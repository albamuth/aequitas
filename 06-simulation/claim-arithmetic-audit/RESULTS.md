# Claim-arithmetic audit — RESULTS

Run date 2026-11-27. Tool: `claim_audit.py` (deterministic, **no seed**). Documents: `00-strategy/Aequitas_{Foundations,Overview,Objections,Conformance,Strategy}.md`, full files, Foundations 0.80.

## 1. The question

> Over the five core documents, enumerate every place a table or a piece of arithmetic is followed by a sentence stating what it shows, and check each conclusion against the digits above it. Report the count of conclusion sentences, the count that do not follow, and the direction each error leans (flatters the project or not). Publish the enumeration convention with the count.
>
> — request `sr-20260926-over-the-five-core-documents-enumerate-every`

## 2. Outcomes declared

Fixed before the last two runs and before any conclusion was judged by hand. The equation detector was repaired twice after first looks at its output (section 6, item 6), so the equation count was not blind to the documents.

| # | Kind | Declared outcome | Would mean |
|---|---|---|---|
| L1 | **Level** | Explicit equations with a wrong result: **0 to 4 per 100** | The arithmetic in the prose is sound. 10 or more per 100 means it is not |
| L2 | **Level** | Digit-bearing conclusions that do not follow: **under 10%** of them | A share of 25% or more would mean the prose cannot be trusted without a checker |
| D1 | Direction | Every error found leans toward the project (flatters) | Matches the two errors found from outside on 2026-09-25 |
| T1 | Instrument | The tool flags a seeded wrong equation and a seeded ungrounded number | Without this the zero in L1 means nothing |

## 3. The enumeration convention (published with the count)

**Class E — equation.** Any text `a op b … = r` where the left side holds only numbers, units, `%`, parentheses and `× ÷ + − · x /`. The left side is evaluated and compared with `r` at the decimals `r` prints. `ok`: within half a last digit. `soft`: off by one last decimal. `hard`: worse. A symbolic left side (`ρ·F·365`) is skipped.

**Class A — marker conclusion.** A sentence that opens with one of: *In plain words · So · Therefore · Thus · Hence · It follows · This shows · This means · The result*, and that has a table row or a class-E equation in the 14 lines up to and including it.

**Class B — table follower.** The first sentence of the first prose line within 3 lines after a table block that holds at least 4 numbers.

**Counted set** = A ∪ B, by (document, line). A sentence with no digit is counted, and the tool cannot check it.

**Grounded.** A number in a conclusion is grounded when it appears (within half of its last printed digit, or ×100, or ÷100) in the table block or the 14 lines above. Numbers 0 to 5, single digits and years are ignored. **An ungrounded number is not a verdict.** Each one went to hand review.

## 4. The numbers

| Document | Equations | ok | hard (tool) | A (sentences) | B (sentences) | A ∪ B (lines) | with a digit |
|---|--:|--:|--:|--:|--:|--:|--:|
| Foundations | 95 | 94 | 1 | 84 | 89 | 142 | 51 |
| Overview | 1 | 1 | 0 | 26 | 10 | 28 | 5 |
| Objections | 15 | 15 | 0 | 17 | 20 | 33 | 16 |
| Conformance | 15 | 15 | 0 | 2 | 18 | 19 | 8 |
| Strategy | 0 | 0 | 0 | 0 | 2 | 2 | 1 |
| **Total** | **126** | **125** | **1** | **129** | **139** | **224** | **81** |

**To quote: 224 conclusion lines enumerated, 81 with a digit.** (Two lines hold two class-A sentences each, so A counts 129 sentences and the union counts lines.)

**The one `hard` equation is the tool's fault.** Foundations line 3421: `300 working days × (12 + 10) = 6,600`. The words "working days" break the left side, so the tool read `(12 + 10) = 6,600`. By hand: 300 × 22 = 6,600. Correct. So **0 of 126 explicit equations are wrong** (0.0 per 100).

**Hand review of the 81 digit-bearing conclusions.** Every sentence with an ungrounded number was read against its source: 15 in class A and 21 in class B. Nearly all were section numbers (§4.7, §5.1), file names, or sums made inside the sentence (25 × 5 + 5 = 130). The grounded ones were read once.

| Verdict | Count | Share of 81 |
|---|--:|--:|
| Follows from the digits above it | **80** | 98.8% |
| Does not follow | **1** | **1.2%** |
| Of the one: leans toward the project | 1 | |
| Of the one: leans against | 0 | |

**The one that does not follow: `Aequitas_Conformance.md` line 74.** The table above it: `N` = 88,000 t, `Y` = 82,000 t, `R` = 6,000 t, coverage 82,000 ÷ 88,000 = 93%. The sentence: *"the network can see 93 of every 100 tonnes that valley grew. Six thousand tonnes were grown by people it holds no records for."*
- 93% is right as arithmetic (93.2%).
- Two parts do not follow. First, Foundations §4.4 says `Y ÷ N` carries the label `not identified` by default, and that a bare coverage percentage is "a number nobody can use". Second, §4.4 says a subscriber can have unrecorded output, "and most will", so the 6,000 t is not all "people it holds no records for".
- **Direction: flatters.** §4.4 names overstated coverage as the error that favours the publisher.

**Hand re-derivation of tables the tool cannot read** (derived columns, not `a = b` text). All agree with the printed digits: §3.0 table (3 rows); §4.4 joiner tables (6 rows); §5.5.3 upper-bound table (4 rows) and the `E_max` multiples (5 rows); §5.5.3 pledge sweep (the `F` = 14 column holds only if ρ* is between 0.2525 and 0.2529, which rounds to the printed 0.253); §5.5.5 self-pledge table (3 rows, 4 columns) and the four-lives table (4 rows); §3.5 world-scale ratios; §5.5.7 gate table (13.4% of 200,000 = 26,800). **About 35 rows, 0 wrong.**

## 5. Reading against the declared outcomes

| # | Declared | Result | Verdict |
|---|---|---|---|
| L1 | 0–4 wrong per 100 equations | **0 of 126** (0.0 per 100) | Met, at the bottom of the band. The stated arithmetic is accurate |
| L2 | under 10% do not follow | **1 of 81 = 1.2%** (one reader) | Met, but see section 6, item 2: one judge, not a checker |
| D1 | all errors flatter | 1 of 1 | **Not testable.** n = 1 |
| T1 | tool flags seeded errors | 12 self-tests pass; 4 seed a wrong result or an invented number | Met |

## 6. What this does not show

1. **The two errors that started this request were not arithmetic errors, and this tool cannot find that kind.** 3.2c's shell chain and 5.5.5's `F` premise were *inferences* ("the gate never binds"; a bound on budgets read as a bound on say). The digits under them were right. They stand in the documents now in repaired form. The pre-repair text was not recovered (this agent has no `git`), so **the tool's recall on its own motivating cases is untested, and probably near zero.** "0 wrong equations" is a statement about sums, not about reasoning.
2. **The 1-in-81 is one reader's judgement, and the reader is the project's own model.** A check whose passing condition is set by the checker fails toward flattery (Foundations §3.5). No second judge was run. Treat 1.2% as a floor, not an estimate.
3. **143 of the 224 conclusion lines have no digit.** Sentences such as "the gate does not bind" or "A3 therefore does three separate jobs" were counted and not checked. They are where the two known errors lived.
4. **The convention misses unmarked conclusions.** A conclusion that does not open with a marker word and is not the first sentence after a table is not in the count. The true number of conclusions is higher than 224.
5. **Tables with derived columns were checked by hand for about 35 rows only.** The five documents hold about 760 table lines with a digit. The rest are unchecked.
6. **The equation detector changed during the run** (a leading-space bug, ASCII minus, a `+` sign, `%` terms). The count went 78 → 94 → 126. Equations with words inside the left side, or a symbolic left side, are skipped. A loose search finds about 20 more lines the tool did not parse.
7. **Copies are counted twice.** Several worked examples appear in both Foundations and Objections or Conformance, so distinct equation texts are fewer than 126.
8. **About 10 "ungrounded" hits were section references.** They were dismissed by hand, which is one more judgement.

## 7. What can be quoted, and what cannot

Can be quoted, with the convention in section 3: **224 conclusion lines enumerated; 81 carry a digit; 1 of the 81 does not follow (flatters); 0 of 126 explicit equations are wrong.**

Cannot be quoted: "about 1% of the project's conclusions are wrong." Items 1 to 3 above say why.

## 8. Re-run

```
cd 06-simulation/claim-arithmetic-audit
python -I test_claim_audit.py          # 12 self-tests
python -I claim_audit.py --out out     # prints the counts, writes out/audit.json
```
No seed (no randomness). The output depends only on the five files. Counts change if any of them changes.
