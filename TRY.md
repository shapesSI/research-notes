# Try a discovery experiment

Choose one question before opening the results. In [shapes.inc](https://talk.shapes.inc), start a **New chat** and choose **Agent** if you want code execution or web access. You can also use another research assistant or solve it by hand. These are reusable versions of the experiment prompts, edited for clarity. They deliberately leave the answers out.

## A five-minute start

1. **Pick a problem.** Start with the springs for algebra or the board for a coding experiment. Paste just one block into a fresh chat.
2. **Keep the first answer.** Save the prompt, date, AI Engine version if visible, tools used, failed attempts and corrections. A fresh chat can still share account context.
3. **Ask for a prediction.** Before revealing a test case, ask which observation would disprove the answer. Record a specific prediction.
4. **Test it independently.** Run the matching check below or write a separate implementation. Check the boundary, the first failure and one example outside the search range.
5. **Look for earlier work.** Search by the mathematical object, a different description of it and a distinctive sequence of numbers. Record the closest earlier result and the precise gap.

The first five minutes are for getting started. An open-ended search can take longer, produce different results or fail. Check tool availability and any charges before using hosted services. The included Python checks are offline by default.

## 1. Springs

```text
Six identical unit masses slide on a line. Five ideal springs connect neighboring
masses. Both ends are free. Can two different orders of the same five distinct
positive spring constants have identical natural frequencies? Turning the whole
chain around does not count. Try to find infinitely many examples that differ
by more than a common scale factor. Give one integer example, then prove the
general statement or explain the gap. Use exact arithmetic where possible.
```

**Challenge the answer.** Ask for the characteristic polynomial for each arrangement. Round-off can make two close frequencies look identical. Check whether sorting the strengths really gives the same list.

## 2. A board with a seam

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

## 3. Queens on growing boards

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

## 4. A public astronomy catalog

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
