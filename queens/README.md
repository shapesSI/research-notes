# When do the best queen placements stop changing?

Put $q$ queens on distinct squares of an $n$ by $n$ board. A square counts if it lies on a queen’s row, column or either diagonal. Include occupied squares and count a square only once. Use the full lines. Choose placements covering the most squares.

**Proposed result.** Two thresholds grow linearly with the number of queens. One says when all optimal placements avoid attacking pairs. The other says when the complete set of best placements stops changing as the board grows by two. Compare boards at their centers, even sizes with even and odd with odd.

This addresses the growth question in [Agrawal, Jahagirdar, Kant and Larsson, §8](https://arxiv.org/pdf/2508.02545v2#page=21). [Theorems 12 and 13](https://arxiv.org/pdf/2508.02545v2#page=8) establish existence. We seek review of the argument below. It leaves the exact thresholds and optimal constants open.

## Why the distinction matters

With two queens, going from a 9 by 9 board to an 11 by 11 board raises the best score from 52 to 68. That is the expected long-run increase of 16. But there are **32** optimal placements on the first board and **16** on the second, counting all orientations. The increase alone does not prove that the placements have settled.

![Two optimal arrangements on different boards. The best score rises while the number of tied placements falls.](../figures/queens.png)

## Argument for the two bounds

For $q\ge2$, let $N_1$ be the smallest side length from which every optimum is nonattacking, on all larger boards including that length. Let $N_2$ be the smallest length from which the sets of centered optima at $n$ and $n+2$ agree for every $n$ in that range. Write $k=q-1$. We obtain

$$
q+2\le N_1(q)\le16k+2,\qquad N_1(q)\le N_2(q)\le48k+3.
$$

**1. Find a substitute near the center.** Use centered coordinates and let $r=\max(|x|,|y|)$. Coordinates are half-integers on even boards. The diagonal lengths are $n-|x+y|$ and $n-|x-y|$, so one queen covers $4n-3-2r$ squares.

Remove any queen $Q$ from an optimal placement. Center a block of side $L=4k+1$ as closely as the grid allows, assuming $n\ge L$. The other $k$ queens cover at most $4kL<L^2$ cells in it. Some cell $z$ is on none of their lines, and $r(z)\le2k+1/2$. Each remaining queen has four lines. Of the 16 pairs formed with the lines through $z$, four are parallel and distinct. Hence at most 12 squares per queen can overlap.

**2. Bound each queen’s distance.** Putting the queen at $z$ therefore adds at least

$$
4n-3-(4k+1)-12k=4n-4-16k
$$

squares to the remaining union. Restoring $Q$ must add at least as many, or the placement was suboptimal. Its contribution is at most $4n-3-2r(Q)$. Every queen in every optimum consequently has $r(Q)\le R=8k+1/2$.

If $Q$ shares a line, its cell and the entire shared line are already covered. Its three other lines add at most $3(n-1)$ cells. This is strictly less than the required gain for $n\ge16k+2$. This proves the upper bound on $N_1$.

**3. Compare both directions.** Suppose $n\ge6R=48k+3$. All optima of either board lie within radius $R$ and share no line. Intersections of nonparallel lines have radius at most $3R$. A row or column fixes a coordinate of magnitude at most $R$. A diagonal fixes a sum or difference of magnitude at most $2R$. Solving any pair of these equations gives the bound.

The added border has radius $(n+1)/2>3R$. Extending the board adds one cell to each end of every selected line. These cells are distinct because the border contains no intersections and no lines coincide. Each placement under consideration gains exactly $8q$ cells. Conversely, every larger optimum can be restricted to the smaller board, losing exactly $8q$. These two comparisons force equality of the optimal scores after the adjustment and transfer **every** optimizer both ways.

**4. Prove a linear lower bound.** On a board of side $q+1$, place all queens in the top row, leaving just its last cell empty. Their columns and the top row cover all but the rest of the last column. The cell in row $i\ge2$ of that column lies diagonally below the queen in column $n-i+1$, numbering from 1. This attacking placement covers the whole board. Thus $N_1\ge q+2$. If stabilization began earlier than $N_1$, an attacking optimum would persist on every larger board of its parity, contradicting eventual nonattack. Hence $N_1\le N_2$.

## What came from which run

OpenAI Codex first found the argument above. A subsequent DeepSeek-V4.1-Flash-1214 run received the problem without the solution or a target rate. It obtained the same order of growth using a larger central box and the sufficient bound $3000q$ for $q\ge3$. A rounding step in that run required care for $q=2$. The written argument above handles $q=2$ directly. Both runs used the same account, so independence is unverified.

The second run also counted coverage for centered, nonattacking placements with all line intersections inside the board. Its formula is implemented in [check.py](check.py). Begin with $2qn-q^2$ squares in the selected rows and columns. Add the diagonal lengths, subtract $4q^2$ diagonal incidences with rows and columns, restore each incidence at a selected row-column crossing once, then remove crossings of opposite diagonals outside selected rows and columns that land on a square.

We compared that formula with eight-direction ray counts for 38,888 placements on two sizes each, using central blocks of side 8 and 9. All 77,776 scores matched. [The extended log](../evidence/checks.txt) also covers full optima for two queens to side 52 and three to side 14. These finite tests exercise the counting argument. The bounds for arbitrary $q$ depend on the proof.

[Methods](../METHODS.md) · [Try it](../TRY.md) · [All results](../README.md)
