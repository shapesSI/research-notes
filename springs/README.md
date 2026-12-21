# Can a spring chain hide its order?

**Yes.** Six equal masses can vibrate at exactly the same natural frequencies in two arrangements of the same five distinct springs. You cannot get from one arrangement to the other by turning the chain around.

![Two spring arrangements with the same spectrum](../figures/springs.png)

Imagine sliding six unit masses on a frictionless line. Join adjacent masses with ideal linear springs and leave both ends free. The five numbers in each row give stiffnesses in consistent units. The two chains can differ in how the masses move during each vibration. The frequencies alone cannot tell these orders apart.

## An infinite family

For any real number $t>3$, set the weakest stiffness to 1 and define

$$
a=\frac{3t(t-1)}{5t-3},\qquad
c=\frac{(t-1)(8t-3)}{(2t-1)(t+3)},\qquad
e=\frac{(t-1)(8t-3)}{5t-3}.
$$

The two orders are $(a,1,c,t,e)$ and $(c,a,1,e,t)$. At $t=6$, multiply both lists by 33 to get the example above. A common scale factor multiplies the squared frequencies by that factor.

The inequalities $1<c<a<t<e$ hold throughout the interval. To see this, put $u=t-3>0$. After clearing positive denominators, the numerator of $c-1$ is $6u^2+20u+12$, and that of $a-c$ is $(t-1)(6u^3+29u^2+42u+18)$. The inequality $a<t$ follows from $3(t-1)<5t-3$, and $e-t=a-1$. In particular, the fourth-smallest to smallest ratio is $t$, so varying it gives infinitely many distinct sets of ratios.

## Exact proof

Write $k_1,\ldots,k_5$ for the spring stiffnesses, with $k_0=k_6=0$. The stiffness matrix $K$ has diagonal $k_{j-1}+k_j$ and off-diagonal $-k_j$ between masses $j$ and $j+1$. The eigenvalues are the squared angular frequencies. There is one zero eigenvalue for translation.

The leading principal determinants of $zI-K$ satisfy $p_0=1$, $p_1=z-k_1$, and, for $2\le j\le6$,

$$
p_j=(z-k_{j-1}-k_j)p_{j-1}-k_{j-1}^2 p_{j-2}.
$$

This follows by expanding the last row. It gives a short finite proof that the two polynomials $p_6$ are identical for the entire family.

1. Put $D=(5t-3)(2t-1)(t+3)$. Each stiffness multiplied by $D$ is a polynomial in $t$ of degree at most four.
2. The coefficient of $z^{6-j}$ is homogeneous of degree $j$ in the stiffnesses by the determinant expansion. The constant term vanishes because every row sums to zero. For $1\le j\le5$, multiply the difference of the two coefficients by $D^j$. Its degree is at most $4j\le20$.
3. [The exact arithmetic check](check.py) evaluates all the differences at the 25 integers from 4 through 28. Every difference is zero. A nonzero polynomial of degree at most 20 cannot have that many distinct roots, and $D$ never vanishes for $t>3$.

For the integer example, the coefficients from highest to lowest degree are

```text
1, -1382, 612271, -108438990, 6914877750, -88944075000, 0
```

Of the 120 permutations, four have that polynomial. They are the two displayed orders and their reversals. This enumeration is about this example only.

## What to review

Different mechanical systems with identical spectra have a long history. [Gladwell (1995), p. 594](https://www.civil.uwaterloo.ca/ggladwell/GW-isospec.pdf#page=4) also gives a useful equivalent formulation. Take a fixed string with equally spaced beads and masses proportional to the reciprocals of the stiffnesses. For the integer example those masses can be $(45,150,66,25,18)$ or $(66,45,150,18,25)$. To see the equivalence, write $K=B^\top W B$ with $B$ the successive-difference matrix and $W$ the diagonal matrix of the five stiffnesses. The nonzero eigenvalues agree with those of $W^{1/2}BB^\top W^{1/2}$, giving the fixed problem with mass matrix $W^{-1}$.

We are looking for earlier work that permutes **the same five distinct strengths** while keeping all six masses equal, or gives the equivalent bead construction. A related [inverse problem for beaded strings](https://personal.math.vt.edu/embree/73103.pdf#page=17) treats additional symmetry conditions. We found no earlier source for this specific family. That is a limited literature observation.

DeepSeek-V4.1-Flash-1214 supplied the family. Its illustrative value $t=2$ fell outside its stated domain. OpenAI Codex selected the in-domain example and verified the family by interpolation. [Methods](../METHODS.md) · [Try it](../TRY.md) · [All results](../README.md)
