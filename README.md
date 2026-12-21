# Four experiments in AI-assisted discovery

Can you reconstruct a chain of springs if you know every spring and every frequency at which the chain vibrates?

[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/), running in the [shapesSI](https://shapessi.inc) agent harness, found an infinite family of counterexamples. Six equal masses can be connected by the same five springs in two different orders with exactly the same frequencies. Even perfect measurements cannot distinguish the two.

The model’s own numerical example fell outside the range of its formula. OpenAI Codex caught that error, chose a valid example and checked the algebra. [Inspect the proof](springs/README.md) or [try the original problem](TRY.md#springs) before reading further.

[Illustrated report](output/pdf/discovery-notes.pdf) · [Code and data](https://github.com/shapesinc/research-notes/releases/latest) · [Methods and attribution](METHODS.md) · [Replication guide](TRY.md)

## A test you can run

Here is a smaller version of the experiment. We supply the five stiffnesses. The original task required finding them. In a [new chat](https://shapessi.inc), ask for a prediction before running the calculation.

```text
Six equal masses slide on a line. Five springs connect them. Both ends are
free. The spring stiffnesses are 33, 75, 110, 198 and 275. Can two different
orders have exactly the same natural frequencies? Reversing a chain doesn't
count. Predict the answer, then check every order using exact arithmetic.
Show your code and output. What changes if you replace 275 with 276?
```

You can also run the [checker](springs/compare.py) locally with Python 3.9 or later, without a chat or network connection. [Download and unpack the source](https://github.com/shapesinc/research-notes/archive/refs/heads/main.zip) first.

```sh
python3 springs/compare.py 33 75 110 198 275
python3 springs/compare.py 33 75 110 198 276
```

<details>
<summary><strong>Compare the two runs</strong></summary>

![Two chains of six masses joined by the same five springs in different orders.](figures/springs.png)

Grouping each of the 120 orders with its reverse leaves 60 arrangements. With **275**, those arrangements produce **59 distinct frequency sets**. The pair above matches. With **276**, there are **60 distinct sets**. The match disappears.

The checker compares the coefficients of the polynomials that determine the frequencies. It uses fractions throughout, so rounding cannot create a false match. [See the derivation](springs/README.md) and [how to diagnose a different result](TRY.md#start-with-a-test-you-can-check).

</details>

## What the four experiments establish

We selected these cases after seeing the outcomes. The roles of the model, its tools and Codex differed substantially across the four runs. We do not know how often a fresh run would succeed, whether the harness improved performance or whether any result is new to the literature.

| Question | What the model found | What we could verify |
| --- | --- | --- |
| [Can a chain hide its spring order?](springs/README.md) | A formula for two orders with identical frequencies | An exact polynomial identity for every parameter greater than 3 |
| [How long does a counting pattern last?](cylinder/README.md) | A pattern on boards nine columns wide, tested from height 17 | Codex found the last exception at 15 and proved the rule for every height from 16 in Lean |
| [When do optimal queen placements settle?](queens/README.md) | Linear growth for two thresholds | Codex derived a proof first. We include the argument for review and 77,776 comparisons against direct counts |
| [Which orbit does a NASA catalog value describe?](gaia/README.md) | A value matching the motion of a system’s center of light | The inferred relative orbit is about 78 times larger. The archive’s field choice still needs expert review |

## Reproduce the calculations

[Download the source ZIP](https://github.com/shapesinc/research-notes/archive/refs/heads/main.zip), unpack it and open a terminal in the folder containing `verify.py`. The checks use Python 3.9 or newer. The default run works offline without an account or additional packages.

```sh
python3 verify.py
```

A successful run ends with **All requested checks passed.** Compare the individual results with the [reference log](evidence/checks.txt), which includes the optional extended and Lean checks.

| Option | What it adds |
| --- | --- |
| `--extended` | More queen boards and two exact counts beyond the published square-board table |
| `--lean` | Check the cylinder theorem and the astronomy arithmetic with [Lean 4.24.0](https://github.com/leanprover/lean4/releases/tag/v4.24.0) on your path |
| `--live` | Compare the saved astronomical measurements with the current NASA Exoplanet Archive over HTTPS |

## What would change our conclusions?

An earlier theorem that implies the spring construction would settle a question of priority. A single board that violates a claimed bound could refute the queen argument. An explanation of how the archive chose its orbital measurement could resolve the Gaia discrepancy. None of these notes has been peer reviewed.

[Send an earlier reference, counterexample or replication](https://github.com/shapesinc/research-notes/issues/new). Please include the claim, the smallest example or source that tests it and what changed. Issues are public.

To investigate a question of your own, [design an experiment](TRY.md#design-a-new-experiment), [record your predictions](RESEARCH-LOG.md) or follow the [step-by-step guide](https://docs.shapessi.inc/discover-new-knowledge).
