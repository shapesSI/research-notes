# Five exact halvings

Wrap the left and right edges of a board together. The top and bottom stay open. Place at most one piece on each square. Two pieces cannot be one row and one column apart diagonally, including across the seam. Count all legal subsets, including the empty board. Keep the squares labeled.

**On a board nine columns wide, the number of placements can be halved exactly five times for every height of 16 rows or more.** Dividing by 32 leaves an odd integer. The last exception is height 15, where the count can be halved seven times.

![The last exception occurs at height 15. All subsequent heights shown have five exact halvings.](../figures/halvings.png)

## Why it holds forever

There are $2^9=512$ possible final rows. Let $v_h(b)$ count legal boards of height $h$ ending in pattern $b$. The vector at height one has value 1 everywhere. At every later step,

$$
v_{h+1}(b)=\sum_{a\text{ compatible with }b} v_h(a).
$$

Two rows are compatible when no occupied position in one faces a diagonal neighbor in the other. The rule only checks adjacent rows. Appending the final row has exactly one inverse, which is deleting it.

Keep the remainder modulo 64 of each entry. Addition preserves remainders. [The data](row-vectors.csv) give the same 512 remainders at heights 22 and 24. The next step is deterministic, so the vectors at 23 and 25 must also agree, and so on. Both states in the repeating pair have total remainder 32. [The preceding totals](totals.csv) are 32 at heights 16 through 21 and 0 at height 15. This proves the exact starting point.

| Height | Number of legal placements | Remainder modulo 64 |
| ---: | ---: | ---: |
| 15 | 5023094945218961864661376 | 0 |
| 16 | 196496651960612756143926304 | 32 |
| 17 | 7697254306584322922534788256 | 32 |

[Run the independent count](check.py) with `python3 cylinder/check.py` from the repository root. The first column in the vector file is a nine-character string with column zero on the left. [The Lean proof](NineBoards.lean) identifies the counted objects with lists of legal rows, proves there are no duplicates and checks the finite certificate before induction. It uses Lean 4.24.0 and the standard library. Its `native_decide` step trusts the compiler. The [axiom report](../evidence/checks.txt) records this dependency.

## Earlier results and the contribution

[Bousquet-Mélou, Linusson and Nevo, Theorem 7](https://arxiv.org/pdf/math/0701890#page=11) studied this geometry. In their notation take $R^c(18,h)$. The coordinates $x+y$ and $(x-y)\bmod 9$ give the row and column. On each row, the nine possible residues of one parity modulo 18 map bijectively to residues modulo 9.

The theorem gives the number of even-size placements **minus** the number of odd-size placements. Here we need their **sum**. At heights 16 and 17 the differences are 0 and 64. Both sums have remainder 32 modulo 64. The earlier signed result gives parity but does not directly give the five halvings.

DeepSeek-V4.1-Flash-1214 [checked the pattern](exploration.py) from 17 to 120. Its [printed table](exploration.txt) shows the run starting one row earlier. It used a shifted index $j$ for physical column $2j+r$ modulo 9 in row $r$. The next row excludes positions $j$ and $j-1$, which accounts for the different-looking code. OpenAI Codex identified the sharp threshold and produced the proof. We found no earlier statement of this threshold. The fixed width is an important limitation.

## Additional numerical check on square boards

A separate run computed the 19 by 19 and 20 by 20 counts. The [published table for OEIS A212271](https://oeis.org/A212271/b212271.txt) stopped at 18 on December 20, 2026. [Both additional terms](squares/extension.txt) agree under two exact methods. One [groups future choices by symmetry](squares/verify.py). The other [splits the board at the middle or by color](squares/middle.py). Run `python3 cylinder/squares/check.py`. The two numbers extend that snapshot. Earlier computation elsewhere remains possible.

[Methods](../METHODS.md) · [Try it](../TRY.md) · [All results](../README.md)
