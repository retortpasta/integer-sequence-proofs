# Unequal neighbouring determinants in nine columns

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a185466) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

For $n\ge1$, let $a_n$ count binary $(n+1)\times9$ arrays in which determinants of adjacent two-by-two windows differ. Windows are adjacent if displaced one cell horizontally or vertically. R. H. Hardin's [OEIS A185466](https://oeis.org/A185466) (28 January 2011) gives a 36-term empirical formula with only even lags.

## Theorem

Write $c_j$ for the coefficient on lag $2j$ in the source, given in order in the list COEFFICIENTS in [verify.py](verify.py). The first three coefficients are 104, 2676, 66061 and the last is 1344. Then

$$
a_n=\sum_{j=1}^{36}c_j a_{n-2j}\qquad(n\ge79).
$$

The left side minus the right at $n=78$ is $1939875840$. The order 72 is minimal for eventual homogeneous recurrences with constant rational coefficients. Each of the two parity subsequences separately has minimal order 36.

## Proof by a vector identity

For two consecutive binary rows $u,v$ let $d_i=u_i v_{i+1}-u_{i+1}v_i$ for $1\le i\le8$. Enumerate all ordered pairs and keep exactly those with $d_i\ne d_{i+1}$ for $1\le i\le7$. There are 7,934 states. Join $(u,v)$ to $(v,w)$ if their two determinant vectors differ at every corresponding coordinate. This tests the vertical comparisons. The 29,506 directed edges therefore enumerate the legal height-three arrays. Since the overlapping row is fixed, a walk of $n-1$ steps corresponds to exactly one legal array, and conversely.

Let $M$ be this adjacency matrix, $e$ the all-ones column and $v_i=M^ie$. Then $a_n=e^{\mathsf T}v_{n-1}$. The finite certificate in the script computes $v_0$ through $v_{78}$ by integer additions over the successor lists. It verifies all 7,934 coordinates of

$$
v_{78}-\sum_{j=1}^{36}c_j v_{78-2j}=0.
$$

Multiplying by $e^{\mathsf T}M^{n-79}$ proves the identity for every indicated height. The vector test is stronger than comparing finitely many total counts. Summing the corresponding residual at exponent 77 gives the nonzero value above.

## Minimality

Set $Q(z)=1-\sum_{j=1}^{36}c_jz^{2j}$. The product $P(z)=Q(z)\sum_{n\ge1}a_nz^n$ has degree exactly 78 by the vector certificate and the last failure. Split $P(z)=P_0(z^2)+zP_1(z^2)$ and write $Q(z)=R(z^2)$. The two parity generating functions are $P_0/R$ and $P_1/R$.

The verifier applies the Euclidean algorithm modulo the prime 1000003 to $(P,Q)$ and to $(P_j,R)$ for $j=0,1$. All three gcds have degree zero, with all leading coefficients nonzero modulo this prime. Thus no common nonconstant factor exists over the rationals, by clearing contents and applying Gauss's lemma. The reduced denominators have degrees 72, 36 and 36. Any eventual recurrence would give a denominator divisible by the corresponding reduced one, proving minimality.

## Scope and verification

Run `python3 verify.py` with assertions enabled. The program imports no sequence terms and uses only the stated recurrence coefficients as a target. It also checks six initial counts against the source. The result concerns width nine, column eight of [A185467](https://oeis.org/A185467). Searches on 10 December 2026 by the identifiers and the neighbouring-determinant condition, including the issues and pull requests of [Left to Solve](https://github.com/lefttosolve2/open-math-agents), found no proof of this width-nine formula. This does not establish priority.
