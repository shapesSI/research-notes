# Four experiments in AI-assisted discovery

**[shapes.inc](https://shapes.inc) Research** · December 2026 · Working notes for public review

[Read the illustrated report (PDF)](output/pdf/discovery-notes.pdf) · [Try the prompts first](TRY.md) · [Download the packet](https://github.com/shapesinc/research-notes/releases/download/v1.0.0/discovery-packet-v1.0.0.zip) · [Give feedback](https://github.com/shapesinc/research-notes/issues/new)

Can you tell how five springs are arranged just by listening to a chain vibrate? Even if you know every spring and can measure every natural frequency perfectly, two different arrangements can give exactly the same answer.

![Six equal masses joined by springs with stiffnesses 110, 33, 75, 198, 275 in the first chain and 75, 110, 33, 275, 198 in the second. The frequencies match.](figures/springs.png)

That pair comes from an infinite family. It was one of four results we selected for a closer look after a series of experiments with **shapesSI**, the agent harness from shapes.inc, running **[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)**. OpenAI Codex set problems, checked results and supplied parts of the mathematics.

## What held up

| Question | Finding | Evidence |
| --- | --- | --- |
| [Can a spring chain hide its order?](springs/README.md) | Two ways of arranging the same five springs match at every frequency, for infinitely many choices of springs. | Polynomial identity and all 120 permutations of one example |
| [How many times can we halve a count?](cylinder/README.md) | On a nine-column cylinder, every board from 16 rows onward has a placement count divisible by 32 but not 64. | Proof checked in Lean and an independent row count |
| [When do the best queen placements stop changing?](queens/README.md) | A proposed proof gives linear growth in the number of queens for two thresholds posed in a [research paper](https://arxiv.org/pdf/2508.02545v2#page=21). | Written argument and 77,776 coverage checks |
| [Which orbit does a catalog number describe?](gaia/README.md) | An archived value for Gaia-14 AB b matches the motion of the system’s center of light. The estimated relative orbit is about 78 times larger. | Two archive tables, the original Gaia fit and an orbital calculation |

These are selected cases. We make no claim of historical priority, peer review or a general success rate. The astronomy note identifies a discrepancy for catalog experts to assess. [Methods and attribution](METHODS.md) explains who supplied each step, how the cases were chosen and where the evidence stops.

## Reproduce the results

Download the [source ZIP](https://github.com/shapesinc/research-notes/archive/refs/heads/main.zip), unpack it and run the following in the top-level folder. Python 3.9 or newer is enough for the default checks. They run locally without an account, network connection or third-party packages.

```sh
python3 verify.py
```

For a more complete check, add any of these options.

| Option | What it adds |
| --- | --- |
| `--extended` | More queen boards and two exact counts beyond the published square-board table |
| `--lean` | Check the board theorem and the astronomy arithmetic with [Lean 4.24.0](https://github.com/leanprover/lean4/releases/tag/v4.24.0) on your path |
| `--live` | Compare the saved astronomy fields against the current NASA Exoplanet Archive over HTTPS |

[Reference output](evidence/checks.txt) includes the extended and Lean checks. The [recipe](TRY.md) also works without installing anything if you only want to try the prompts.

## What would change our minds?

We especially welcome an earlier source for the spring permutation or the nine-column threshold, a counterexample to the queen argument, or a documented explanation for the Gaia field. [Open an issue](https://github.com/shapesinc/research-notes/issues/new) with the case, the specific claim and your source or smallest reproducible example. Please keep personal data and private conversations out of public issues.
