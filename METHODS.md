# How the four experiments were run

From December 18 to 20, 2026, we ran several open-ended investigations and a separate set of 25 questions asked in two ways, for 50 chats in that set. The springs came from that set. The cylinder and catalog investigations were separate. The question about queen placements was a later follow-up.

After reviewing the answers, we picked four cases with a precise claim, a check someone else could run and a specific question for a reviewer. We left out failed attempts, known demonstrations and weaker claims. The four cases span different experiments. They cannot tell us how often a fresh run would succeed.

## System and roles

| Part of the experiment | What it did |
| --- | --- |
| [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) | Generated the answers and chose which available tools to request. This is the model identifier in the saved generation records for the featured runs. |
| [shapesSI](https://shapessi.inc) agent harness | Passed the request to the model, ran permitted tools and returned their output. We did not repeat these tasks with the same model outside the harness, so we cannot measure its effect. |
| OpenAI Codex | Wrote the problems, requested follow-ups, checked calculations, searched for prior work and developed some of the mathematics. The resulting notes have not been peer reviewed. |

“Expert” described how Codex worded a question. The two spring requests asked for the same kind of construction. One described weights and springs. The other asked for a one-parameter family of isospectral weighted path Laplacians. Codex supplied the constraints and left the construction and proof to the model.

## What each request left to the model

### Springs

- **Given.** Six equal masses, free ends, five positive stiffnesses, two orders unrelated by reversal and a request for infinitely many ratios.
- **Model contribution.** The everyday-language run produced the two orders, a formula and an algebraic argument. Its example used $t=2$ outside the stated domain $t>3$. The technical version returned the same family after a follow-up asking for direct algebra. The follow-up allowed repeated values. The resulting family still has distinct strengths for $t>3$.
- **Codex contribution.** Verified the domain and the polynomial identity, then used $t=6$ for the [integer example](springs/README.md). Both chats used the same account. We count one construction.

### Nine-column cylinder

- **Given.** The placement rules and the instruction to find a general law for repeated halving. Codex left the dimensions and conjecture open. The request allowed code and excluded web search.
- **Model contribution.** Generated tables for several widths. The [exploration](cylinder/exploration.py) tests nine columns at heights 17 through 120. The final answer emphasized another width. The evidence for this observation comes from the code and [printed table](cylinder/exploration.txt).
- **Codex contribution.** Identified the last exception at 15, compared the 512 remainders at heights 22 and 24, and wrote the [Lean proof](cylinder/NineBoards.lean) for all heights from 16. This settles the fixed-width case. A law with both dimensions growing remains open here.
- **Separate computation.** Another request asked for the 19 and 20 square-board counts beyond the published table. Two [independent counting programs](cylinder/squares) agree with the reported integers. Neither count is needed for the nine-column proof.

### Queen placements

- **Given.** The paper, its definitions and both growth questions. Codex asked for reasoning from the problem alone and withheld its own proof and proposed rate.
- **Model contribution.** Derived linear growth for both thresholds, including a sufficient upper bound of $3000q$ for $q\ge3$, and a coverage formula. No tool calls were visible. A rounding step needed separate treatment for two queens.
- **Codex contribution.** Had derived the [tighter argument presented here](queens/README.md) first. Checked the later coverage formula against direct counts. Shared account history means the model’s answer cannot establish an independent second discovery.

### Gaia-14 AB b

- **Given.** Look for a consequential physical inconsistency, use public observations, rule out alternative explanations and quantify a check. Codex did not specify a catalog, object or field.
- **Model contribution.** Chose the target, compared the catalog with the original paper and flagged the match with the photocenter, the combined light of the system. At Codex’s request it checked a numerical inconsistency in [Lean](gaia/Row.lean).
- **Codex contribution.** Repeated the archive queries, distinguished the relative orbit from motion about the common center of mass, and [checked a second inequality](gaia/Orbit.lean). These checks establish a mismatch between scales. They cannot determine the archive’s intent.

## What a replay means

The [replication guide](TRY.md) contains edited prompts. It distinguishes a short exercise with supplied numbers from the original search problem. Separate chats on the same account may share context. We also cannot tell whether a result appeared in the model’s training data. A new chat may use a different model version or different tools.

The verification code lets readers check the published results even if a fresh run fails to find them. A passing calculation establishes neither the original search path nor who first discovered the result.

## What is verifiable

- **Exact calculations.** The [spring checker](springs/check.py) uses fractions. A degree bound turns the finite evaluations into a polynomial proof. The [board checker](cylinder/check.py) rebuilds all 512 row residues for each height from 1 to 24. An additional pair of programs verifies two larger square boards.
- **Formal proofs.** The [cylinder file](cylinder/NineBoards.lean) verifies the counting interpretation, divisibility and sharpness. It uses a compiler-trusted finite check. [Row.lean](gaia/Row.lean) and [Orbit.lean](gaia/Orbit.lean) establish arithmetic with stated inputs. No formal system verifies the astronomical identification or historical priority.
- **Written argument.** The [queen proof](queens/README.md) treats all larger sizes. Its software checks the coverage identity, growth on selected pairs and exact optima for small boards. It is not a formal proof.
- **External observation.** The [archive extract](gaia/archive.csv) contains the fields needed to compare both public records with [Gaia Table 10](https://arxiv.org/html/2612.06171v1#S6.T10). A future live query may change.

The reference run used `python3 verify.py --extended --lean` with Python 3.9.6 and Lean 4.24.0. [Output and axiom reports](evidence/checks.txt) are included. Run `python3 verify.py --live` to recheck the NASA records. This last option uses the network. Lean version managers may download the toolchain on first use.

## Prior work and limitations

We searched by mathematical description and by equivalent formulations, including reciprocal bead masses, tilted cylinders, independent sets on diagonal grids and centered queen covers. For the board question we searched the [OEIS main-term and title downloads](https://oeis.org/wiki/Download) across 402,998 entries, checked [A212271](https://oeis.org/A212271) and selected related extended tables, and looked for the exact counts. The main download does not include every extended table. The technical notes link the closest sources we found. No search can rule out unpublished work or earlier results expressed in other terms.

The public materials include the mathematical inputs, reusable prompts, selected calculation records, verification code and results. They exclude private account records, raw chat exports and correspondence. No account access is needed to inspect the evidence.

[Return to the report](README.md) · [Suggest an earlier reference or correction](https://github.com/shapesinc/research-notes/issues/new)
