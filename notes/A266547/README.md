# Lexicographic order against decreasing line sums

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a266547) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

Let $T(n,k)$ count binary $n$ by $k$ arrays with both rows and columns lexicographically nondecreasing, while the row sums and column sums are nonincreasing. R. H. Hardin's [OEIS A266547](https://oeis.org/A266547), dated 31 December 2015, gives empirical recurrences for the first four widths, including order 17 for width four.

## Result

For every fixed $k$, $T(n,k)$ is a quasipolynomial for positive $n$. The generating series $F_k(z)=\sum_{n\ge1}T(n,k)z^n$ has the following reduced denominators. Write $C_1=1-z$ and let $C_j$ for $j>1$ be the cyclotomic polynomial of order $j$ in $z$.

| Width | Denominator | Minimal eventual recurrence order | Least quasiperiod |
|---:|---|---:|---:|
| 1 | $C_1$ | 1 | 1 |
| 2 | $C_1^2 C_2$ | 3 | 2 |
| 3 | $C_1^3 C_3$ | 5 | 3 |
| 4 | $C_1^6 C_2^3 C_3 C_4 C_5$ | 17 | 60 |

For width four the corresponding numerator, in increasing degree starting at zero, has coefficients

$$
(0,2,2,-2,0,-2,-1,1,5,4,3,-1,-2,-2,-1,4,2,-2).
$$

## Reduction to cones

Fix a nonempty subset of the $2^k$ binary words and place them in strictly increasing lexicographic order $w_1,\ldots,w_m$. These are the distinct rows of a candidate matrix. Discard the list if their weights increase anywhere or its columns are out of lexicographic order. Repeating each word a positive number of times preserves all these tests.

The multiplicities $u_1,\ldots,u_m$ must be positive integers satisfying

$$
\sum_{j=1}^m (w_{j,i}-w_{j,i+1})u_j\ge0\qquad(1\le i<k).
$$

The remaining count is thus over the cone cut out by these inequalities and $u_j\ge0$, excluding all its coordinate-zero faces. The grading is $n=\sum_j u_j$. This procedure counts every eligible matrix exactly once.

For each cone take the slice of grade one, a bounded rational polytope. Triangulate using its own vertices. For example, order the vertices and recursively cone the first vertex over triangulations of the facets missing it using the induced order. This is compatible on common faces by the same recursion. The cones on the relative interiors of all simplices, including their faces, partition the nonzero cone. A relative interior is either entirely admissible or contained in a coordinate-zero face, since all vertices are nonnegative.

For a simplicial piece let $v_1,\ldots,v_s$ be the primitive integral ray generators and let $d_i$ be their coordinate sums. Every lattice point of its relative interior is uniquely an integral point in the region $\sum t_iv_i$ with $0<t_i\le1$, plus a nonnegative integer combination of the rays. Indeed subtract the ceiling minus one of each positive coefficient. The first region is bounded and has grade at most $\sum_i d_i$. Hence the series of this piece has denominator $\prod_i(1-z^{d_i})$ and numerator of at most the same degree. All poles are roots of unity and the polynomial part is at most constant. Partial fractions give a quasipolynomial for all positive heights. The pole orders and root orders in a reduced denominator give the degree and the least quasiperiod, respectively, by taking the maximum pole order minus one and the least common multiple of root orders.

## Why 24 heights suffice

For every support, the script obtains the primitive rays by enumerating sets of $m-1$ independent active inequalities. Signed maximal minors span their kernel, and we take the primitive sign that satisfies all constraints. This finds precisely the vertices of the grade-one section after normalization. A support is infeasible if and only if some coordinate vanishes on every ray, since otherwise the sum of all rays is positive in every coordinate.

Let $e_d$ be the largest number of distinct rays of grade $d$ on any one feasible support. No simplicial piece uses more. Thus $B=\prod_d(1-z^d)^{e_d}$ is a common denominator and $BF_k$ has degree at most $\deg B$ by the piece bound. The script checks these data by exhaustive enumeration.

| Width | Feasible supports | $(e_1,e_2,e_3,e_4,e_5)$ | Degree of $B$ |
|---:|---:|---|---:|
| 1 | 2 | $(1,0,0,0,0)$ | 1 |
| 2 | 3 | $(1,1,0,0,0)$ | 3 |
| 3 | 5 | $(1,1,1,0,0)$ | 6 |
| 4 | 14 | $(1,4,2,1,1)$ | 24 |

No larger grade occurs. The program counts positive multiplicities by choosing their strictly increasing partial sums through $\deg B$. It multiplies the resulting coefficients by $B$, truncates at the proved degree bound, and verifies the proposed fractions by exact cross-multiplication. Coprimality follows by the Euclidean algorithm modulo 101 with all leading terms preserved. A lower-order eventual recurrence would supply a smaller denominator, which is impossible.

## Checks and context

Run `python3 verify.py`. The finite computation is part of the proof. See also Colin Barker's empirical series for [A266542](https://oeis.org/A266542) (10 January 2019). A search on 10 December 2026 by table number, individual widths and the lexicographic and line-sum conditions, including the issues and pull requests of [Left to Solve](https://github.com/lefttosolve2/open-math-agents), found no proof of the width-four statement. No priority claim is made. The exact minimal periods and recurrence orders for larger widths are outside this result.
