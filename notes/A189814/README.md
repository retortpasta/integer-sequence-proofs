# The sharp quadratic threshold for right triangles on a rectangular grid

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a189814) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

This is the original short version. The [expanded paper](https://github.com/retortpasta/oeis-a189814/blob/main/paper/main.pdf) includes a uniform expansion, square constants and a discussion of earlier square formulas. A separate [supplement](https://github.com/retortpasta/oeis-a189814/blob/main/paper/criterion.pdf) studies the error for a family of integer rectangles. [日本語の解説](https://github.com/retortpasta/oeis-a189814/blob/main/README.ja.md)

Let $T(n,k)$ count unordered nondegenerate right triangles among points of $\{0,\ldots,n\}\times\{0,\ldots,k\}$, with $n,k\ge1$. R. H. Hardin's [OEIS A189814](https://oeis.org/A189814) lists empirical quadratics for the first fourteen columns. A [2013 discussion of the rectangular lattice problem](https://math.stackexchange.com/questions/131880/the-amount-of-right-triangles-on-a-finite-square-rectangular-lattice) asks for the threshold and all three coefficients. Our grid has $n+1$ points across and $k+1$ points vertically.

**Theorem.** For every $k$ there is a quadratic $P_k$ with leading coefficient $k(k+1)$ such that $T(n,k)=P_k(n)$ exactly for $n\ge k^2$. When $k\ge2$ the last discrepancy is

$$
T(k^2-1,k)-P_k(k^2-1)=4.
$$

## Exact enumeration

Axis-parallel legs give $4\binom{n+1}{2}\binom{k+1}{2}$ triangles by selecting a rectangle and its right-angle corner. Otherwise all coordinates of the two leg vectors are nonzero. Write the ordered vectors from the right angle as $(a,b)$ and $(c,d)$. The orthogonality condition is $ac=-bd$.

Enumerate the following finite list, allowing repeated spans:

1. Choose nonzero integers $b,d$ in $[-k,k]$ with $h=\max(0,b,d)-\min(0,b,d)\le k$.
2. For each positive divisor $a$ of $|bd|$, set $c=-bd/a$ and $w=\max(0,a,c)-\min(0,a,c)$.

The restriction $a>0$ halves the ordered count by reflection in a vertical axis. This compensates exactly for the two orders of the legs. The number of translations for a given pair of vectors is the product of the horizontal and vertical offsets available to its bounding box. Thus, using $[x]_+=\max(x,0)$,

$$
T(n,k)=k(k+1)n(n+1)+\sum (k+1-h)[n+1-w]_+.
$$

Let $P_k(n)$ be the same expression with $n+1-w$ in place of its positive part. This is the promised quadratic. The error is

$$
T(n,k)-P_k(n)=\sum (k+1-h)[w-n-1]_+.
$$

## The extremal span

For every listed shape,

$$
w\le a+|c|\le a|c|+1=|bd|+1\le k^2+1,
$$

using $(a-1)(|c|-1)\ge0$. The maximum occurs, for example, at $b=d=k$, $a=1$, $c=-k^2$. Every summand in the error is nonnegative, so the exact equality range follows.

For $k\ge2$, equality at the maximum requires $|b|=|d|=k$ and the vertical span forces the signs to agree. Also $a$ must equal 1 or $k^2$. These four ordered choices with $a>0$ all have $h=k$. At $n=k^2-1$ each contributes one to the error and all smaller spans contribute zero.

## Evaluation and verification

Write $P_k(n)=k(k+1)n^2+B_kn+C_k$. Direct summation gives the fourteen empirical columns.

| $k$ | $B_k$ | $C_k$ | First exact $n$ |
|---:|---:|---:|---:|
| 1 | 4 | −2 | 1 |
| 2 | 26 | −42 | 4 |
| 3 | 88 | −240 | 9 |
| 4 | 228 | −930 | 16 |
| 5 | 468 | −2478 | 25 |
| 6 | 886 | −6080 | 36 |
| 7 | 1480 | −12216 | 49 |
| 8 | 2344 | −23112 | 64 |
| 9 | 3516 | −40434 | 81 |
| 10 | 5090 | −67626 | 100 |
| 11 | 7016 | −105016 | 121 |
| 12 | 9564 | −162094 | 144 |
| 13 | 12572 | −236518 | 169 |
| 14 | 16230 | −337676 | 196 |

Run `python3 verify.py` to recover all fourteen polynomials and test the threshold through $k=25$. It independently enumerates triples of grid points on 54 small grids and checks the Pythagorean relation.

## Source status

The [table dated 28 April 2011](https://oeis.org/A189814/internal) lists column formulas. Specific small cases already have formal work in [A189807](https://lefttosolve.com/p/oeis-a189807), [A189808](https://lefttosolve.com/p/oeis-a189808) and [A189809](https://github.com/lefttosolve2/open-math-agents/issues/163552). The latter discusses a separate recurrence-range error. The result here covers every column and gives its exact last discrepancy. Searches on 10 December 2026 by sequence identifiers and rectangular-grid right-triangle counts, including GitHub issues and Left to Solve pull requests, did not identify an earlier proof of this full threshold statement. No claim of priority is made.
