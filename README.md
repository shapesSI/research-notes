# Can an AI model discover something new?

We asked [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) to look for mathematical patterns and possible errors in published data. Could it find something people had missed, then show enough evidence for someone else to check?

We’re sharing **four experiments for public review**. The model found a way to rearrange five springs without changing a single vibration frequency. It also spotted a possible mix-up between two measurements in a NASA catalog. Two other experiments ask when a counting pattern becomes permanent and when the best chess positions stop changing.

**Do the results hold up, and has anyone published them before?** We’ve included the prompts, proofs, data and code so you can check the claims and point us to earlier work. We haven’t established that any of the four results is new.

[Read the six-page report](output/pdf/discovery-notes.pdf) · [Try the problems before seeing the answers](TRY.md#try-an-original-problem) · [Send feedback](#what-would-change-our-conclusions)

## Who did what?

**OpenAI Codex designed the tests.** For one set of 25 questions, it wrote two versions of each problem. One asked whether two different spring arrangements could vibrate at exactly the same frequencies. The [specialist version](TRY.md#springs) asked for *isospectral path Laplacians*, two matrices with the same eigenvalues. Both left the solution to the model.

**DeepSeek-V4.1-Flash-1214 proposed answers.** It ran in the [shapesSI](https://shapessi.inc) agent harness, the software that let it run code, search public sources and read the results. The instructions varied. In the astronomy experiment the model chose what to investigate. In the queens experiment Codex supplied a published question and asked for a proof from the definitions alone.

**Codex checked the answers.** It reran calculations, looked for earlier publications and sometimes supplied a missing proof. Below we separate those contributions for each result. [Read the experimental record.](METHODS.md)

We picked these four examples after seeing the answers. You can’t use them to estimate how often the model succeeds. We didn’t repeat the tests with the tools turned off, so we don’t know whether the model would have done as well without them.

## A worked example with five springs

Imagine someone takes apart a chain of six identical weights joined by five different springs. You have all the parts and a list of every frequency at which the chain vibrates. **Can you put the springs back in the right order?**

![Rows A and B connect six weights with the same springs in two orders. A uses 110, 33, 75, 198, 275. B uses 75, 110, 33, 275, 198.](figures/springs.png)

Each number tells you how stiff a spring is. The two chains use exactly the same parts. Turning one around won’t give you the other. Yet **every frequency matches**, so even a perfect measurement of the frequencies leaves two possible answers.

**What the model found.** Codex supplied the number of springs and asked for infinitely many examples. It gave no stiffnesses. DeepSeek-V4.1-Flash-1214 found a formula for two arrangements that match for every value of a parameter greater than 3.

**What we checked.** The model’s first illustration used 2, outside that range. Codex used 6 and multiplied all five stiffnesses by 33 to get the example above. It then [proved that the formula works throughout the range](springs/README.md) by checking a polynomial identity with exact arithmetic.

**What might be new.** Researchers already knew that different systems can vibrate at the same frequencies. The narrower question is whether someone has published this family using [the same five distinct springs and six equal masses](springs/README.md#what-to-review).

### Try changing one spring

Start a [new chat](https://shapessi.inc) and paste the request below. This shorter test supplies the numbers so you can concentrate on checking the claim.

```text
Six equal masses slide on a line. Five springs connect them. Both ends are
free. The spring stiffnesses are 33, 75, 110, 198 and 275. How many different
orders are possible if turning a chain around doesn't count? How many
distinct sets of natural frequencies do they produce? Predict both numbers,
then use exact arithmetic to check every order. Show your code and output.
Change only 275 to 276. Does the answer change?
```

Or [download the code](https://github.com/shapesinc/research-notes/archive/refs/heads/main.zip), unzip it and run these two commands in the folder containing `verify.py`. You’ll need Python 3.9 or later.

```sh
python3 springs/compare.py 33 75 110 198 275
python3 springs/compare.py 33 75 110 198 276
```

<details>
<summary><strong>Compare the two runs</strong></summary>

Grouping each of the 120 orders with its reverse leaves 60 arrangements. With **275**, they produce **59 distinct frequency sets**. With **276**, all **60** sets differ. Changing a single stiffness breaks the match.

The [checker](springs/compare.py) compares the polynomials that determine the frequencies. It uses exact fractions throughout, so rounding cannot create a false match. [Troubleshoot a different result.](TRY.md#start-with-a-test-you-can-check)

</details>

## Three more findings

### [A counting rule that holds forever](cylinder/README.md)

Wrap a board into a cylinder by joining its left and right edges. Count the ways to place pieces so no two are one step apart diagonally. On a board nine columns wide, **from 16 rows onward, you can divide the count by two exactly five times before it turns odd**. At 15 rows you can do it seven times.

**Who found what.** Codex gave the rules and asked for a pattern. DeepSeek-V4.1-Flash-1214 tested several widths. Its [code](cylinder/exploration.py) checked the nine-column pattern from 17 to 120 rows. Codex found the exact starting point and showed why the pattern must repeat. [Lean verified the proof](cylinder/NineBoards.lean).

**What to review.** [Earlier work](cylinder/README.md#earlier-results-and-the-contribution) gives the difference between the counts for even and odd numbers of pieces. Can it also establish this rule for their sum?

### [When the best chess positions stop changing](queens/README.md)

Arrange queens to cover as many squares as possible. On boards of 9 by 9 and 11 by 11, the best score for two queens rises from 52 to 68, yet the number of winning arrangements falls from 32 to 16. How large must the board be before the same arrangements keep winning?

**Who found what.** Codex had already derived a proof when it gave DeepSeek-V4.1-Flash-1214 the [published problem](https://arxiv.org/pdf/2508.02545v2#page=21). It withheld the answer and proof. Both arguments say that the required side length grows in proportion to the number of queens. They say the same for the point beyond which no winning queens attack one another. Both runs used the same account, so we can’t rule out access to earlier context.

**What to review.** The paper proved that both thresholds exist. The [proposed proof here](queens/README.md#argument-for-the-two-bounds) addresses how fast they grow. We checked 77,776 coverage scores against direct counts. The conclusion for every number of queens still depends on the proof.

### [A possible mix-up in a NASA catalog](gaia/README.md)

The planet Gaia-14 AB b takes about 3.7 years to orbit two stars. Its listed orbit is only about one thirtieth the size of Earth’s. How could such a short orbit take so long?

**Who found what.** Codex asked for a consequential inconsistency in a public astronomy catalog. DeepSeek-V4.1-Flash-1214 chose the catalog and the planet. The listed value and both error bars match the small wobble of the system’s combined light in [the discovery paper](https://arxiv.org/html/2612.06171v1#S6.T10). Codex checked both archive tables and used the masses and period to calculate a relative orbit **about 78 times larger**.

**What to review.** The discrepancy is reproducible. An archive specialist could clarify how the value was chosen and which orbit the field is intended to describe. We have no confirmation of a catalog error.

## Check the evidence or try your own question

- **Repeat the calculations.** [Download the full packet](https://github.com/shapesinc/research-notes/releases/latest), unzip it and run `python3 verify.py` from the folder containing that file. The default checks work offline with Python 3.9 or later. Look for **All requested checks passed.** The [reference log](evidence/checks.txt) also includes the optional checks below.
- **Repeat a model run.** Pick an [original problem](TRY.md#try-an-original-problem) and save the first answer before reading the solution. A fresh run may use different tools or reach a different conclusion.
- **Test your own idea.** Use the [step-by-step guide](https://docs.shapessi.inc/discover-new-knowledge) to choose a question, make a prediction and keep a test case hidden. Record what happened in the [research log](RESEARCH-LOG.md).

<details>
<summary><strong>Optional checks for the proofs, larger boards and live archive</strong></summary>

| Command | What it checks |
| --- | --- |
| `python3 verify.py --extended` | More queen placements and two exact counts beyond the published square-board table |
| `python3 verify.py --lean` | The board theorem and astronomy arithmetic with [Lean 4.24.0](https://github.com/leanprover/lean4/releases/tag/v4.24.0) installed |
| `python3 verify.py --live` | The saved measurements against the current NASA Exoplanet Archive over HTTPS |

</details>

## What would change our conclusions?

A single earlier reference can settle a question of priority. For example, the spring result might appear in a paper about beads on a string. A small counterexample can expose a gap even when thousands of numerical checks pass.

[Open a public issue](https://github.com/shapesinc/research-notes/issues/new) with the claim you checked, a reference or example, and what you think it changes. A page number, a failing input or a short independent calculation is enough. None of these notes has been peer reviewed.
