# What the experiments can show

These notes report selected work from December 18-20, 2026. We selected cases with a sharply stated claim, an inspectable check and a specific question for a reviewer. We looked across open-ended investigations and a separate 50-chat exploration of 25 questions, each asked in two styles. The queen follow-up was an additional run. The collection is neither a random sample nor a pre-registered benchmark. We omit incomplete attempts, known demonstrations and weaker claims. Selection happened after the outcomes were visible.

## System and roles

We ran the experiments in [shapesSI](https://shapessi.inc) using its agent harness. The harness passed the question to the model, ran permitted tools on request and returned the outputs to the model. The saved generation records for the featured runs identify **[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)**. This is the recorded generation identifier. It does not identify every auxiliary service or guarantee a future run will use that release.

**OpenAI Codex** served as experimenter and verifier. It composed prompts, compared results against the literature and supplied additional mathematics and code. No independent human review or endorsement from a provider, author or data archive is implied.

| Case | Problem supplied to the run | Contribution of DeepSeek and its tools | Contribution of Codex |
| --- | --- | --- | --- |
| [Springs](springs/README.md) | Six equal masses and a family of rearrangements of the same five positive springs | Gave the two permutations, a parameterization and an algebraic argument, using code | Checked the domain, replaced an out-of-range illustration and verified the polynomial identity |
| [Cylinder](cylinder/README.md) | Diagonal exclusion on a wrapped board and a search for divisibility patterns | Chose widths, generated tables and explicitly tested the plateau on width nine | Identified the sharp threshold, found the repeating state and wrote the Lean proof |
| [Queens](queens/README.md) | The two growth questions, with no proposed rate or proof supplied in the prompt | Gave a linear bound and a coverage calculation without visible tool calls | Had already derived a proof. Checked the later argument and supplied the tighter proof presented here |
| [Gaia-14](gaia/README.md) | Find a consequential inconsistency in a public astronomical catalog | Chose the catalog and target, used web and calculation tools, compared against the paper and then checked an integer inequality in Lean | Repeated the queries, distinguished the orbital scales and verified a conservative inequality |

## What a replay means

The [recipe](TRY.md) reconstructs the problems without giving away the answers. The prompts are edited for reuse. In the board investigation a follow-up asked for a conclusion after extended exploration. The final response emphasized a different width. The width-nine observation is traceable to the saved [exploration code](cylinder/exploration.py) and [output](cylinder/exploration.txt). In the astronomy investigation a second request explicitly asked for a Lean check.

Separate chats on one account do not establish isolation from earlier context. The first and second queen arguments in particular should not be counted as independent discoveries. Neither prior exposure through training nor the effect of the harness can be isolated here. We did not run a matched comparison against the same model without the harness. The packet supports checking the results without reproducing the original AI behavior.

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
