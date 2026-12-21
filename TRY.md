# Replicate a result or test a new question

The [short test](#start-with-a-test-you-can-check) supplies the inputs and lets you check the answer locally. The [four research problems](#try-an-original-problem) leave more of the search to the model. You can also [design a new experiment](#design-a-new-experiment) around a question of your own.

## Start with a test you can check

The original experiments used [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/). To repeat one, open [shapesSI](https://shapessi.inc) and select **New chat**. Record the AI Engine shown in your run. Versions and available tools may differ from [the original experiments](METHODS.md). Long runs can use [credits](https://docs.shapessi.inc/shapeskills#engines-and-credits).

**1. Ask for a prediction.** Give the shape the rules, keep the comparison case out of the chat and wait for a concrete answer.

```text
I have six identical unit masses sliding on a line, with one ideal spring
between each neighboring pair. Both ends are free. The stiffnesses are
33, 75, 110, 198 and 275. If I measure every natural frequency, can I
recover the order, up to turning the chain around? Before running code,
make a prediction and tell me what result would change your mind. Stop there.
```

**2. Test the prediction.** Save the first answer. Send this follow-up in the same chat.

```text
Test every ordering in Python. Compare exact characteristic polynomials of
the stiffness matrices. Group mirror images together. Show a matching pair
if one exists, the number of orders tested and how many distinct frequency
sets you found. Include the code and the output. Explain the result in plain
language and flag any difference from your prediction.
```

Open **Details** under the reply to inspect a completed code run when available. If the reply only proposes code, ask the shape to run it and report the exit status. If a tool is unavailable, use the local command below. Do not mistake suggested output for a run.

**3. Change one input.** Before opening the comparison below, ask your shape to make a second prediction.

```text
Change only 275 to 276. Record your prediction first. Rerun the same test
and show me exactly what changed. If a match disappears, explain why this
one change cannot prove what happens for all spring choices.
```

<details>
<summary><strong>Compare both results and diagnose a mismatch</strong></summary>

| Final stiffness | Orders after grouping reversals | Distinct frequency sets |
| --- | ---: | ---: |
| 275 | 60 | 59 |
| 276 | 60 | 60 |

For the first set, `110 33 75 198 275` and `75 110 33 275 198` match. The second set has no such pair. The two chains have the same masses throughout. A chain with fixed ends would be a different experiment.

- **120 orders** means the run may still count each chain and its reverse separately.
- **Every chain matches one other** usually means the checker is reporting reversals.
- **Unexpected ties** can come from rounding. Compare the full polynomial coefficients.
- A **passing check** establishes what happens for these inputs. [The general proof](springs/README.md) uses a family of formulas and a degree bound.

</details>

**4. Try strengths of your own.** After [downloading the files](https://github.com/shapesinc/research-notes/archive/refs/heads/main.zip), run these from the unpacked folder with Python 3.9 or newer. The second line changes one input. The third tests a different chain. The checker accepts three to seven distinct positive numbers, including fractions.

```sh
python3 springs/compare.py 33 75 110 198 275
python3 springs/compare.py 33 75 110 198 276
python3 springs/compare.py 1 2/3 3 4
```

## Design a new experiment

Pick a question whose answer could surprise you. The easiest starting points are a rule with a boundary, a table that stops early or two sources that disagree. Keep one observation out of the first prompt. For published data, a fresh chat alone cannot guarantee that the AI Engine has never encountered the answer.

### Choose a question and a test

```text
Ask me what topic I care about and what data I can share. Suggest three
small questions I can test in a chat. For each, give me the simplest
explanation, one competing explanation and an observation that would tell
them apart. Recommend one based on how easily another person could check it.
Wait for my choice before searching or calculating.
```

| Start with | Keep hidden | A useful next question |
| --- | --- | --- |
| A surprising pair of spring orders | A nearby stiffness value | Which changes preserve the match, and can you predict one before testing it? |
| A pattern in counts | The next two heights | Does the rule survive a different width or an extra row? |
| Two tied queen placements | A larger board | Does the score change while some best placements disappear? |
| A value in a public catalog | A second source for the same object | Do the two numbers describe the same physical quantity? |

For a personal project, use an anonymized table you have permission to share. For example, predict next week’s attendance at a meetup from earlier weeks. Compare against repeating last week’s number. A useful local prediction and a result new to a field are different achievements.

### Keep the next example out of sight

```text
Use only what I gave you. Write a precise rule and one prediction for the
case I kept back. State the units, acceptable error and what would count
as failure. Give a simple baseline to beat. Stop after the prediction so
I can save it before I reveal the observation.
```

Then supply the withheld case. If you changed the rule after seeing the answer, use another untouched example for the next test.

```text
Keep the first prediction unchanged. Score it and the baseline using the
criterion we agreed on. If the rule failed, find the smallest failing
example. If it passed, test a nearby input where it should fail. Check the
answer a second way and tell me which assumptions both methods share.
```

### Look for an earlier answer

```text
Now search for an earlier result. Try alternate terminology, equivalent
formulations and distinctive numbers from the example. Give me the closest
primary source, its date and the specific theorem, table or passage. Spell
out what it already implies and the smallest claim still unresolved. If
you cannot check a source, say so.
```

An earlier result can look very different. A spring problem can appear as a string of beads with reciprocal masses. A count of even placements minus odd ones can answer a parity question without determining the exact number of halvings. Absence from search results never establishes priority.

### Save enough for someone else to disagree

```text
Write a short research note. Include the exact question, prompt and inputs,
what we predicted before testing, the first failure, the independent check,
the closest earlier work and the remaining uncertainty. Separate my choices
from yours. Include runnable code, versions and expected output. End with
one specific question for a reviewer. Do not publish or contact anyone.
```

[Copy the research log](RESEARCH-LOG.md). Save it privately until you have removed personal details and checked what you can share.

## Try an original problem

These prompts recreate the goals of the original experiments. We edited them for reuse. A fresh run can take a different path and can fail. Save the prompt, date, visible AI Engine version, tools and corrections.

### Springs

```text
Six identical unit masses slide on a line. Five ideal springs connect neighboring
masses. Both ends are free. Can two different orders of the same five distinct
positive spring constants have identical natural frequencies? Turning the whole
chain around does not count. Try to find infinitely many examples that differ
by more than a common scale factor. Give one integer example, then prove the
general statement or explain the gap. Use exact arithmetic where possible.
```

**Challenge the answer.** Ask for the characteristic polynomial for each arrangement. Round-off can make two close frequencies look identical. Check whether sorting the strengths really gives the same list.

<details>
<summary><strong>Ask the same question in mathematical language</strong></summary>

The original study used two versions of each question. This version gives the same search a specialist’s vocabulary. Try it in another chat before comparing the two approaches.

```text
Find a one-parameter family of isospectral weighted path Laplacians on
six vertices with free ends. The five positive edge weights must agree
as multisets. Exclude reversal and require the ratios to vary. Prove
equality of characteristic polynomials and state the parameter domain.
```

Record what each attempt found before showing it the other answer. A repeated result on the same account may reflect shared context.

</details>

### A board with a seam

```text
Join the left and right edges of a rectangular board, leaving the top and bottom
open. Each square can hold at most one piece. Two occupied squares cannot be
one row and one column apart diagonally, including across the seam. Count the
empty placement and keep all squares labeled.

How many times can you divide the total count by two before it becomes odd?
Explore widths up to 11 with code. Pick a pattern that might continue forever.
Predict two heights you have not yet tested. Give a proof or identify the
precise step you still need. Use only the problem statement and local arithmetic.
```

**Challenge the answer.** Ask for a second counting method and a board that almost breaks the proposed rule. Matching a few totals alone cannot establish a pattern forever.

### Queens on growing boards

```text
Place q queens on separate squares of an n by n chessboard. Count every square
in any selected row, column or diagonal once, including occupied squares. Use
entire lines. Maximize that count.

For each q, it is known that eventually every best placement has no attacking
pair. Also, for each parity of n, the full set of best placements eventually
stays the same when you center the board and grow its side by two. How quickly
do the two smallest such cutoffs grow with q? Prove upper and lower bounds
from first principles. Use only this prompt. Do not search for solutions.
```

**Challenge the answer.** Ask whether a proof about the score also covers every tied placement. Compare both directions when a new border is added.

### A public astronomy catalog

```text
Choose a public astronomy catalog. Look for one physical inconsistency that
could change how someone interprets an object. Choose the object and method
yourself. Use public data, primary papers and modest calculations only.
Check units, uncertainties, coordinate conventions and alternative definitions.
Show the query, what the source says, a prediction that separates competing
explanations and the strongest objection. Report no finding if the evidence
is weak. Do not contact anyone or change any data.
```

**Challenge the answer.** Ask whether two sources measured different physical quantities using the same units. Insist on the original table, its definitions and the quoted uncertainties.

## Compare after trying

Run these from the repository root. Each command checks the example in this packet. A different valid solution may need its own verifier.

| Experiment | Offline check | Explanation |
| --- | --- | --- |
| Springs | `python3 springs/check.py` | [Proof](springs/README.md) |
| Cylinder | `python3 cylinder/check.py` | [Proof](cylinder/README.md) |
| Queens | `python3 queens/check.py` | [Argument](queens/README.md) |
| Astronomy | `python3 gaia/check.py` | [Source comparison](gaia/README.md) |

For a compact write-up, use one paragraph each for the question, prediction, test, closest previous work and remaining uncertainty. State what you changed after seeing the answer. [Share a correction or replication](https://github.com/shapesinc/research-notes/issues/new) using only material you intend to make public.
