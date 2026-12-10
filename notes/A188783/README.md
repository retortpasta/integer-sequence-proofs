# The parity polynomials of bishop tours and the minimal recurrence for eight visits

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a188783) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

On an $n\times n$ chessboard, count ordered lists of $q$ distinct squares such that each consecutive pair lies on a common diagonal. The initial square counts as a visit. Let $B_q(n)$ denote this number. [OEIS A188783](https://oeis.org/A188783) records an empirical rational generating function, an explicit parity formula and a recurrence of order 17 for $q=8$.

**Theorem.** For fixed $q\ge1$ and $n\ge2$, $B_q(n)$ agrees with a polynomial of degree at most $q+1$ on each parity class of $n$. For $q=8$ the recorded formulas are correct and the **minimal eventual recurrence order is 16**.

## A degree bound independent of the board size

Set $L=n-1$. With zero-based cell coordinates $(x,y)$, define

$$
u=x+y-L,\qquad v=x-y.
$$

This gives a bijection onto the integer pairs with $|u|+|v|\le L$ and $u+v\equiv L\pmod 2$. Indeed the inverse uses $2x=L+u+v$ and $2y=L+u-v$. A move changes exactly one coordinate.

Label each distinct $u$ by its order of first appearance, and do the same separately for $v$. The resulting sequence of label pairs is a pattern. It uses $r$ and $s$ labels respectively with $r+s\le q+1$, since every step introduces at most one new label. Its bipartite graph has one edge for each visited pair. It is connected, as successive edges share a vertex.

For a fixed pattern, actual integers assigned to the $u$ labels must be distinct, and likewise for $v$. By connectedness, all the $u$ values have a common parity $p$, and all the $v$ values have parity $L-p$. For every label define

$$
a_i=|u_i|,\qquad b_j=L-|v_j|.
$$

The numbers $a_i,b_j$ belong to $[0,L]$, all have parity $p$, and each edge requires $a_i\le b_j$.

Fix $p$, a weak ordering of all these magnitudes and transformed magnitudes, and whether the first and last distinct values equal $0$ and $L$, respectively. Discard any order incompatible with the edge inequalities or endpoint parities. Since $L>0$, the endpoints are distinct. The number of sign choices depends only on these fixed data. In a tied group of one type, a nonzero magnitude permits two signs used without repetition, while zero permits just one. For $u$ the zero case occurs at $a_i=0$, and for $v$ at $b_j=L$.

If $g$ distinct interior values remain to be assigned, their number of choices is $\binom{N_p}{g}$, where $N_p$ counts integers of parity $p$ strictly between 0 and $L$. For either fixed parity of $n$, $N_p$ is affine in $n$. The binomial is polynomial and vanishes when too few integers are available. Its degree is at most $g\le r+s\le q+1$. Summing over the finite patterns, parities and orders proves the bound.

## Exact evaluation at eight visits

Write $D(x)=(1-x)^{10}(1+x)^6$ and $P(x)=8x^4\sum_{j=0}^{11}c_jx^j$ with the following coefficients.

| $j$ | $c_j$ | $j$ | $c_j$ |
|---:|---:|---:|---:|
| 0 | 48 | 6 | 6924788 |
| 1 | 10841 | 7 | 5849090 |
| 2 | 164036 | 8 | 3007252 |
| 3 | 980511 | 9 | 1111577 |
| 4 | 2981932 | 10 | 201048 |
| 5 | 5786766 | 11 | 23391 |

We claim $\sum_{n\ge1}B_8(n)x^n=P(x)/D(x)$. Partial fractions give parity polynomials of degree at most nine for this proper fraction. Equality at ten distinct sizes per parity from $n=2$ through $21$ therefore suffices. At $n=1$ both sides are zero.

Here is the exact counting algorithm used for the certificate. Grow a pattern from a single pair by changing one label at a time. Try each previously introduced label of the selected type and one fresh label. Reject repeated pairs. This gives 1716 ordered patterns. The verifier uses 94 groups. It puts the smaller side first when the sizes differ, retains the original order for equally sized sides, and then canonically relabels each side independently. Axis exchange is valid because the diamond and parity constraint are symmetric. Multiplicities of the ordered patterns are retained.

Choose the smaller side as the $u$ side, and enumerate all injective assignments there for both parities. For each $v_j$ the available values are integers of the prescribed parity with absolute value at most $L-\max_{i\sim j}|u_i|$. The bound itself has that parity, so there are

$$
d_j=L+1-\max_{i\sim j}|u_i|
$$

choices. The available sets are nested. Sort these sizes as $d_1\le\cdots\le d_s$. The number of ways to complete the assignment is

$$
\prod_{j=1}^{s}\max(0,d_j-j+1).
$$

All earlier choices lie in the next set. This justifies each subtraction. The verifier accelerates the sum by ordering the chosen $u$ values by decreasing absolute value with ties broken by the signed value. Each permutation of label ranks then specifies which neighbour attains each maximum.

Run `python3 verify.py`. The integer counts match the generating function and the source's separate explicit polynomial formula for $n=1,\ldots,21$. A direct search in ordinary board coordinates checks $n\le5$. The degree bound turns the two sets of ten equalities into an identity for all $n\ge2$.

## Minimality and source status

Both $P(1)$ and $P(-1)$ are nonzero by the coefficient table. Thus the reduced denominator is $D$, of degree 16. Every eventual constant-coefficient recurrence gives a denominator divisible by $D$, so its order is at least 16. The order-17 lag polynomial in the source is $(1-x)D(x)$, which gives a valid redundant recurrence.

The original [sequence of 10 April 2011](https://oeis.org/A188783) is row eight of [A188777](https://oeis.org/A188777). The three empirical targets were contributed by Václav Kotěšovec on 1 September 2012. Searches on 10 December 2026 for the identifiers, bishop tours and the recurrence, including GitHub issues and Left to Solve pull requests, found no prior proof of the stated degree bound and this evaluation. This does not establish priority.
