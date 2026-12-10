# Catalan cubes and near-maximal sets on a triangular grid

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a244500) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Results

On a unit triangular lattice, take the triangular board with $n$ points on each side. Let $T(n,k)$ count the $k$-element sets avoiding pairwise distance $\sqrt3$, and let $M$ be the largest possible size. We prove the empirical patterns in [OEIS A244500](https://oeis.org/A244500), including the count one below the maximum for $n=3j-1$.

Write $t_j=j(j+1)/2$, $C_j=\binom{2j}{j}/(j+1)$, and let $b_j$ be the three-letter count specified below. For $j\ge1$ the results are

| Side | Maximum size | Number attaining it |
|---|---:|---:|
| $3j$ | $3t_j$ | $C_{j+1}^3$ |
| $3j-1$ | $3t_j$ | $1$ |
| $3j-2$ | $j(3j-1)/2$ | $b_j^2$ |

Furthermore $T(3j-1,3t_j-1)=3j^2$. The algorithm for the final row gives $b_{11}=31910904$, hence **1,018,305,794,097,216** maximum configurations at side 31.

## Two partitions into cliques

Use triples $(a,b,c)$ of nonnegative integers with sum $n-1$. For differences with sum zero, squared distance is $(\Delta a)^2+\Delta a\Delta b+(\Delta b)^2$, half the sum of the three squared differences. Thus forbidden edges have differences given by permutations of $\pm(2,-1,-1)$ with a common choice of sign. In particular every edge preserves all pairwise differences modulo 3.

At $n=3j$ or $3j-1$ exactly two of the three coordinates agree modulo 3. Indeed all equal or all distinct would give sum divisible by three. The agreeing pair splits the board into three isomorphic noninteracting classes. Fix the class $a\equiv b\pmod3$.

First take $n=3j$. Index the cells by $p=(A,B)$ with $A,B\ge0$ and $h=j-1-A-B\ge0$. Denote the index triangle by $D_j$. Each cell has points

$$
U_p=(3A,3B,3h+2),\qquad V_p=(3A+1,3B+1,3h).
$$

For $h\ge1$ there is also $W_p=(3A+2,3B+2,3h-2)$. These lists exhaust the class by residues. Write $e=(1,0)$ and $f=(0,1)$. Each pair $U_p,V_p$ is an edge. Attach each $W_p$ to the pair at $p+e$. Direct subtraction shows that all three form a clique. This partitions the class into $t_j$ cliques. A second such partition attaches $W_p$ to the pair at $p+f$ instead.

All $U$ points form an independent set of size $t_j$. At equality in the upper bound every clique in each partition is hit exactly once. If $H$ is the set of selected $W$ indices, the set of missing pairs must be both $H+e$ and $H+f$. A nonempty finite set cannot be invariant under translation by $e-f$, so $H$ is empty.

Exactly one point per pair is now chosen. From the forbidden differences, $V_p$ conflicts precisely with $U_p,U_{p+e},U_{p+f}$ among existing $U$ points. Thus choosing $V$ forces $V$ at both successors whenever present. The $U$ indices form an order ideal of $D_j$, and every such ideal works. Its row lengths are exactly the partitions inside the staircase $(j,j-1,\ldots,1)$. Their boundaries give monotone paths in a square of side $j+1$ staying on one side of the diagonal. Reflection after the first forbidden step counts these as $\binom{2j+2}{j+1}-\binom{2j+2}{j}=C_{j+1}$. Independence of the three classes gives the cube.

## Uniqueness and a single missing point

For $n=3j-1$, adding one to $c$ embeds this class into the preceding one. Only the $V$ points on the outer line $A+B=j-1$ disappear. Thus the all-$U$ solution still attains $t_j$. Any $V$ choice at equality would propagate to the deleted line, giving uniqueness.

Consider a set of size $t_j-1$ in one class. Let $P,H$ be its chosen $V,W$ indices and let $M_0$ be the set of missing $U$ indices. Each clique partition gives disjoint subsets $P$ and $H+e$ of $M_0$, or $P$ and $H+f$, respectively. Also

$$
|M_0|=|P|+|H|+1.
$$

If $H$ is empty, a $V$ of largest index sum would force its two distinct successor $U$ points to be absent outside $P$. There is only one such omission, so $P$ is empty. This leaves $t_j$ ways to omit a single $U$.

If $H$ is nonempty, decompose it into maximal consecutive runs in direction $e-f$. The union $(H+e)\cup(H+f)$ has size $|H|$ plus the number of runs, because a run of length $s$ contributes $s+1$ consecutive successors, disjoint for distinct runs. Hence $H$ is one run on a line $A+B=d$, and $M_0$ consists exactly of $P$ together with that successor interval on line $d+1$.

If $P$ is nonempty, a member of largest index sum forces both successors into the interval outside $P$. The member must then lie on line $d$ and belong to the run $H$, since consecutive pairs in the successor interval have precisely the run as predecessors. This contradicts the edge $V_pW_p$. Thus $P$ is empty. If $d<j-2$, a selected $W_p$ would also forbid $U_{p+e+f}$ on line $d+2$, impossible. Conversely each nonempty run on line $j-2$ works, since on that line a $W$ conflicts only with its two successor $U$ points among the $U$ family. There are $t_{j-1}$ such runs, zero when $j=1$.

The deficient class therefore contributes $t_j+t_{j-1}=j^2$ choices. Each of the other two classes is forced to its unique maximum. Choosing the deficient class gives $3j^2$.

## The square case and its row algorithm

For $n=3j-2$ the residue triples are all equal or all distinct. These split into three noninteracting classes, the equal case and the two cyclic orders of three distinct residues. Adding one to $c$ embeds the equal class into the preceding board's $a\equiv b$ class, retaining every all-zero-residue point. Therefore its unique optimum consists of those $t_j$ points.

One cyclic order has triples of the form

$$
3(A,B,D)+r,\quad A+B+D=j-2,\quad
r\in\{X=(0,1,2),\ Y=(1,2,0),\ Z=(2,0,1)\}.
$$

The other order is isomorphic by a coordinate swap. Each index triple forms a clique of three points. Taking the same letter everywhere attains the upper bound $t_{j-1}$ in each class. Thus the total maximum size is $t_j+2t_{j-1}$. The count is the square of the number $b_j$ of legal assignments of one letter per index triple. For $j=1$ the assignment is empty.

For clarity the following rule computes $b_j$ without constructing a graph. Arrange the cells by increasing $B$, and within a row by increasing $A$, starting at index 0. Row lengths decrease from $j-1$ to one. The rows and adjacent-row tests are

- Each row consists of an initial string of $X$ letters followed by any string of $Y,Z$.
- If a longer row has $Y$ at position $i$ and the next row has that position, the next letter there is $Y$.
- A $Z$ at position $i$ in the shorter row requires a $Z$ at position $i+1$ in the longer one.

Indeed between different cells a forbidden pair must have index difference a permutation of $(1,0,-1)$, since any coordinate difference of two indices would yield a point difference of at least four there. Substituting the three residue vectors for the index directions $(1,0,-1),(0,1,-1),(-1,1,0)$ gives, respectively, the forbidden ordered pairs

$$
\{YX,ZX\},\qquad\{YX,YZ\},\qquad\{XZ,YZ\}.
$$

These yield exactly the three rules. Give the empty row weight one. The weight of each longer row is the sum of weights of compatible rows one shorter. Summing weights at length $j-1$ gives $b_j$. This completes all cases.

## Sources and verification

Heinrich Ludwig's [A244500](https://oeis.org/A244500) of 29 June 2014 marks the observations empirical. Its [companion A244506](https://oeis.org/A244506) of 11 July 2014 records the square pattern and ten counts. We index by $j$ in the side $3j-2$. Eric W. Weisstein's [A297537](https://oeis.org/A297537) and [A033536](https://oeis.org/A033536) also record maximum counts. The identities themselves were known as statements. A search on 10 December 2026 for the identifiers, Catalan cubes, triangular honeycomb acute knight graphs and [Left to Solve issues and pull requests](https://github.com/lefttosolve2/open-math-agents/issues?q=A244500) found no prior proof of the complete classification including the one-below-maximum count. This does not establish priority for any separate identity.

Run `python3 verify.py` with assertions enabled. It computes the row weights through $j=11$ and checks the first ten squares against the published counts. An independent deletion recurrence on the original distance graph computes the entire independence polynomial through side 15. These checks supplement the proof for arbitrary side lengths.
