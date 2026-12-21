# How we tested two claims

We selected two results after reading the answers. In one case a model chose the problem and spotted a mismatch between a catalog and a paper. In the other it constructed an infinite family for a problem we supplied. Both give a reader a short calculation that could expose a mistake.

These are case studies. We ran several open-ended investigations and a separate set of 25 questions in two wordings, for 50 chats in that set. The spring problem came from that set. The astronomy search was separate. Dividing two by 50 would mix different experiments and give a meaningless success rate.

## Roles and records

| Contributor | Role |
| --- | --- |
| [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) | Proposed explanations, chose which available tools to request and worked through the arguments. We checked the model identifier in the generation records, including the follow-up review. |
| [shapesSI](https://shapessi.inc) agent harness | Passed the requests to the model, executed permitted tools such as web search and code, and returned the results. We did not run a comparison with tools disabled. |
| OpenAI Codex | Wrote the questions, acted as the math reviewer, requested follow-ups, searched for earlier work and built the public checks. Contributions to each result are separated below. |

The experiments and review ran December 18–21, 2026 UTC. The [replication guide](TRY.md) contains edited prompts, including both an open search and exercises with the inputs supplied. Account history can carry between chats. Repeating an answer on the same account does not count as independent discovery. We cannot tell whether an answer was in the training data.

## Gaia-14 AB b

**The search.** Codex asked for a consequential inconsistency in public observations, plausible alternative explanations and a quantitative test. It left the catalog, object and field open. DeepSeek-V4.1-Flash-1214 identified the target, traced the smaller orbit to the photocenter in the [Gaia paper](https://arxiv.org/html/2612.06171v1#S6.T10) and checked an [arithmetic inequality in Lean](gaia/Row.lean) on request.

**The review.** Codex retrieved both NASA Exoplanet Archive records, reconstructed the relative orbit and [checked its scale in Lean](gaia/Orbit.lean). Codex then tested the inverse period, the archive’s starlight formula and the effect of changing one entry in a fixed comparison group. The [astronomy note](gaia/README.md) gives the source tables, exact queries, assumptions and sensitivity checks.

**What almost went wrong.** We asked the model to find a stronger case or overturn this one. A calculation tool timed out. Its alternative relied on a 13-Jupiter-mass classification cutoff. The [archive’s inclusion criteria](https://exoplanetarchive.ipac.caltech.edu/docs/exoplanet_criteria.html) allow up to 30, so we rejected that argument. Codex also flagged a misplaced mass factor in a proposed search formula. No catalog-wide error rate follows from that search.

**The final challenge.** Codex supplied the Gaia inputs and asked for the strongest objection. The model proposed the implied total mass check and reconstructed the wobble from the light and mass fractions. Codex verified both in [Python](gaia/impact.py). The two lengths can coexist. Our question is whether a measurement of the system’s center of light was used where the calculation needed the planet’s relative orbit.

The Gaia authors already distinguish these motions. We searched for earlier reports under Gaia-14 AB b and HD 224810, including references to the photocenter, insolation and both orbital scales. We found no earlier correction in that search. We have no confirmation from the archive about its field mapping or the priority of the observation.

## Five springs

**The question.** Codex asked for infinitely many non-equivalent examples with six equal masses, free ends and two orders of the same five positive spring constants, excluding reversal. The technical wording used the language of weighted path Laplacians. “Expert” described the wording of a question. Codex did not supply the construction.

**The answer.** The everyday-language run produced the two orders, a formula and an algebraic argument. Its numerical example used $t=2$ outside the stated domain $t>3$. The technical run returned the same family after a follow-up asking for direct algebra. The follow-up allowed repeated values. The resulting family still has five distinct strengths for $t>3$. We count one construction.

**The review.** Codex checked the domain, chose $t=6$ for the integer example and verified the polynomial identity with exact arithmetic. [The proof](springs/README.md) explains why testing 25 inputs suffices for polynomials of degree at most 20. Changing 275 to 276 removes the match in a separate exhaustive check. Similar inverse problems are well known. Our search included equivalent systems of beads on a string. A citation establishing this particular family would settle the question of prior work.

## How to repeat the checks

From the unpacked [release](https://github.com/shapesSI/research-notes/releases/latest), run the first command with Python 3.9 or later. It works offline. The other commands are optional.

```sh
python3 verify.py
python3 verify.py --live
python3 verify.py --extended --lean
```

- Compare the first run with the [saved output](evidence/checks.txt). It reads the archive snapshots and verifies the spring construction.
- The live run also compares the saved rows with the current NASA/IPAC tables. If a row changes, inspect the dates and fields before using the old conclusion.
- The last run includes regression tests from the [previous edition](https://github.com/shapesSI/research-notes/releases/tag/v1.2.0) and checks the formal calculations with Lean 4.24.0. A version manager may download Lean on first use. The [extended output](evidence/extended.txt) includes the axiom reports.

The packet includes the inputs, checks and results needed to review the claims. Private conversations and account records are excluded. A successful run can verify arithmetic and still leave both the archive’s intent and the history of a mathematical result unresolved.

[Return to the report](README.md) · [Send a citation or correction](https://github.com/shapesSI/research-notes/issues/new)
