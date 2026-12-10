# Distinct arrays of adjacent determinants of sorted binary matrices

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a226870) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/main.pdf)

**Problem.** For a binary $(n+1)\times(k+1)$ matrix whose rows and columns are each in lexicographically nondecreasing order, form the $n\times k$ array of determinants of consecutive two-by-two blocks. Let $T(n,k)$ count distinct output arrays. Different inputs can give the same output. Set $T(0,k)=1$.

R. H. Hardin's [OEIS A226870](https://oeis.org/A226870) (20 June 2013) gives empirical degrees and ranges for $1\le k\le5$. We prove the degree for **every** fixed width and certify the five stated ranges. The degree and leading coefficient arguments do not require computation.

## Result

For $k\ge1$ put $b=2^{k-1}$ and $r=3b-1$. Eventually $T(n,k)$ is a polynomial in $n$ of degree $r$ with leading coefficient $C_k/r!$, where

$$
C_1=1,\qquad C_k=6^{b/2}/2\quad(k\ge2).
$$

For widths $1,2,3,4,5$ the polynomial holds from $n=1,1,2,6,14$, respectively, within the original positive domain. For the last three widths the preceding term differs from the polynomial by $-1$. No exact onset for larger widths is asserted.

## 1. How many nonzero rows can the output have?

For consecutive input rows $u,v$, write $D(u,v)_i=u_i v_{i+1}-u_{i+1}v_i$. Equal rows give the zero vector. Removing all copies but one from each run of equal input rows preserves the order of both rows and columns and merely removes some zero output rows.

Divide the ordered list of possible input rows into $b$ groups of four,

$$
p00,\quad p01,\quad p10,\quad p11,
$$

where $p$ is the binary prefix of length $k-1$, identified with its integer value. For any prefix, $D(p00,p01)=0$. Thus a visited group contributes at most two nonzero transitions within it, whether all four words occur or fewer. Between groups there are at most $b-1$ transitions. The bound is $r$.

Delete zero output vectors and call the resulting word the **reduced output**. To have length $r$, every group must contribute twice and every transition between groups must be nonzero. After removing repetitions, the only possibilities within a group are

| Choice | Suffixes visited | Condition |
|---|---|---|
| A | 00, 01, 10, 11 | always |
| B | 01, 10, 11 | always |
| C | 00, 10, 11 | last bit of $p$ is 1 |

Indeed, any three-word choice containing both 00 and 01 fails. In C the first transition gives a nonzero vector exactly when the preceding bit is 1, so C is excluded for the empty prefix too. A transition from $p11$ to the next group's first word has a nonzero determinant at the leftmost changed prefix bit and its successor. Here the bit changes from 0 to 1 with the succeeding bit changing from 1 to 0.

All choices are compatible with column order. Adjacent prefix columns receive their first difference in ascending order since every prefix occurs in sequence. In the initial group, 01 and then 10 establish the required comparisons for the last two positions and, if present, the last prefix position with its successor.

In the initial group A and B give the same reduced output. For each later group, the last component of the incoming determinant vector is 1 for B and 0 otherwise. The last component of the first nonzero internal vector is 0 for C and $-1$ otherwise. Since the nonzero transitions occupy fixed positions in the reduced output, these choices give distinct words. The $b/2-1$ later even prefixes offer two choices each and the $b/2$ odd ones offer three, proving the formula for $C_k$ for $k\ge2$. The empty prefix gives one word for $k=1$.

## 2. Polynomiality and the leading coefficient

For a fixed reduced output of length $s$, there are $s+1$ gaps for zero rows, including the ends. Each realization with distinct input rows specifies a vector of required zero counts in the gaps. Repeating an input row inserts an arbitrary number of zeros at that point without changing lexicographic order. Thus feasible gap lengths form a finite union of sets $a+\mathbb N_0^{s+1}$, one per realization with repetitions removed. Every nonempty intersection has the same form, with a componentwise maximum as lower bound.

The generating function by total output length for such an intersection is $x^{s+\sum a_i}/(1-x)^{s+1}$. By inclusion-exclusion, each feasible reduced output contributes an eventual polynomial of degree $s$ and leading coefficient $1/s!$ because the alternating sum over nonempty subsets of the realizations is one. There are finitely many reduced outputs since $s\le r$. Summing proves the theorem on degree and leading coefficient.

## 3. Exact starting indices

The following finite verification proves the onsets without fitting a polynomial to a prefix. Define $F_k(x)=\sum_{n\ge0}T(n,k)x^n$ and $P_k(x)=(1-x)^{r+1}F_k(x)$.

A partial input has state $(u,S)$, where $u$ is its last row and $S$ contains adjacent column pairs already strictly ordered. Initially all weakly increasing rows are possible, with their strict comparisons marked. Append any $v\ge u$ in lexicographic order, requiring every descent in $v$ to lie in $S$. Add all ascents in $v$ to $S$ and emit $D(u,v)$. This is precisely the first-difference test for the columns.

To count outputs once each, keep the set of **all** possible states after the same output word. For each symbol take the union of its possible destinations and discard empty destinations. All nonempty sets accept. A nonzero symbol strictly increases the minimum possible row in lexicographic order. A zero symbol enlarges the set by inclusion or leaves it unchanged, since each row can repeat. Consequently the graph with self-loops removed is acyclic, and every loop uses the unique zero symbol.

Let $L$ be the maximum number of vertices on a path from the start ignoring loops. A path of $\ell$ vertices visited without the loops contributes $x^{\ell-1}/(1-x)^h$ after allowing them back, where $h$ counts its vertices with loops. There is at most one such vertex in each stretch of zero transitions, because a zero self-loop precludes another zero destination. Thus $h\le r+1$. It follows that $P_k$ has degree at most $L+r$. Computing the coefficients through that bound is an exact certificate.

Run `python3 verify.py` with Python 3.9 or later. The verifier constructs the graph, checks its height inequalities, counts words by length, multiplies by $(1-x)^{r+1}$, and compares small cases with direct enumeration of input matrices.

| $k$ | States | Labeled edges | $L$ | $\deg P_k$ | Top coefficient | $P_k(1)$ |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 5 | 3 | 2 | 1 | 1 |
| 2 | 15 | 40 | 7 | 5 | 2 | 3 |
| 3 | 77 | 386 | 15 | 13 | −1 | 18 |
| 4 | 471 | 5,077 | 31 | 29 | −1 | 648 |
| 5 | 3,962 | 104,564 | 68 | 61 | −1 | 839,808 |

If $m=\deg P_k$, the eventual polynomial is $\sum_{j=0}^m [x^j]P_k(x)\binom{n-j+r}{r}$, using the polynomial convention for binomials. This is exact for $n\ge m-r$ since all terms with $j>n$ then vanish. At $n=m-r-1$ only the term $j=m$ can contribute a spurious value, equal to $(-1)^r[x^m]P_k$. For $k=3,4,5$ this equals 1, giving the claimed error and the sharp thresholds.

## Sources and limits

The degree and ranges come from [A226870](https://oeis.org/A226870). The individual width examples include [A226867](https://oeis.org/A226867), [A226868](https://oeis.org/A226868) and [A226869](https://oeis.org/A226869). A search on 10 December 2026 by table number, related identifiers and sorted determinant arrays, including indexed formalization projects, found no proof of the all-width statement. The OEIS describes empirical observations. No priority or peer-review claim is made.
