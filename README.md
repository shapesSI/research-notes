# Can an AI model discover something new?

We asked DeepSeek to investigate a series of problems in mathematics and astronomy. We wanted to know whether the model could spot something people had missed and produce evidence that anyone could check.

We’re sharing **four experiments for public review**. In one, the model found a way to rearrange five springs without changing a single vibration frequency. In another, it flagged a possible mix-up between two measurements in a NASA catalog.

**Do the results hold up, and has anyone published them before?** We’ve included the prompts, proofs, data and code so you can check the claims and point us to earlier work. We haven’t established that any of the four results is new.

[Read the six-page report](output/pdf/discovery-notes.pdf) · [Try the problems before seeing the answers](TRY.md#try-an-original-problem) · [Send feedback](#what-would-change-our-conclusions)

## How the experiments worked

We ran [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) in the [shapesSI](https://shapessi.inc) agent harness. The harness let the model request tools, such as a Python interpreter or a web search, and use the results in its next step. OpenAI Codex posed the questions, checked the work and contributed some of the proofs.

We chose these cases after seeing the results of a larger set of experiments. They show what happened in individual runs. They leave open how often the model succeeds and how much the harness contributed. [See the selection process and who did what.](METHODS.md)

## A worked example with five springs

Imagine someone takes apart a chain of six identical weights joined by five different springs. You have all the parts and a list of every frequency at which the chain vibrates. **Can you put the springs back in the right order?**

![Rows A and B connect six weights with the same springs in two orders. A uses 110, 33, 75, 198, 275. B uses 75, 110, 33, 275, 198.](figures/springs.png)

Each number tells you how stiff a spring is. The two chains use exactly the same parts. Turning one around won’t give you the other. Yet **every frequency matches**, so even a perfect measurement of the frequencies leaves two possible answers.

The original question gave DeepSeek no spring values. It found a formula that generates infinitely many pairs like these. Its own numerical example fell outside the range of the formula. Codex caught the error, worked out the example above and [verified the general result](springs/README.md).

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

### [How long can a counting pattern last?](cylinder/README.md)

Wrap a board into a cylinder and count the ways to place pieces so no two pieces are one step apart diagonally. On a board nine columns wide, DeepSeek noticed that the count kept dividing evenly by two exactly five times. It tested the pattern from 17 rows onward.

Codex found that the rule starts at **16 rows**. At 15 rows you can divide seven times. A [proof checked in Lean](cylinder/NineBoards.lean), a formal proof checker, explains why there are no more exceptions.

### [When do the best chess positions stop changing?](queens/README.md)

Place queens to cover as many squares as possible. As the board grows, the winning score can increase predictably even while some winning arrangements disappear. How big must the board get before the winners settle down?

The [proposed proof](queens/README.md#argument-for-the-two-bounds) says the required side length grows in proportion to the number of queens. Codex found an argument first. DeepSeek later reached the same growth rate on the same account, so independence is uncertain. We checked 77,776 scores against direct counts. The general argument still needs review.

### [Which orbit does a NASA catalog entry describe?](gaia/README.md)

DeepSeek found a planet whose listed orbit looked too small for the time it takes to go around its two stars. The number and both error bars match the small wobble of the system’s combined light in the discovery paper.

The orbit inferred from the published masses and period is **about 78 times larger**. We [checked both archive tables](gaia/archive.csv). An archive specialist could clarify how the value was chosen.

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
