# Counting four-column arrays with opposite diagonal and axial tests

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a252508) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Statement

Let $S=\{0,2,5,6,7\}$. Fill an $(n+2)\times4$ rectangle with entries from 0 to 3. In **each** three-by-three window, all row and column sums must lie in $S$, and both diagonal sums must lie outside $S$. For $n\ge1$, let $a_n$ count such arrays.

We prove the empirical recurrence in [OEIS A252508](https://oeis.org/A252508), including the exact starting index, and determine its minimal order and the limiting ratio. Define

$$
\begin{aligned}
Q(x)={}&(1-x^2)(1+x+x^2)(1-2x^3)(1-4x^3)\\
&\cdot(1-x+2x^2-x^3)(1-2x-3x^2-x^3)\\
&\cdot(1-7x^3-x^6-5x^9)\\
&\cdot(1-12x^3+18x^6-11x^9).
\end{aligned}
$$

Writing $q_i=[x^i]Q(x)$, we have

$$
\sum_{i=0}^{34}q_i a_{n-i}=0\qquad(n\ge42).
$$

The left side is $-440$ at $n=41$. No homogeneous rational constant-coefficient recurrence of order less than 34 holds eventually. The ratio $a_{n+1}/a_n$ tends to the real root greater than three of $z^3-2z^2-3z-1=0$.

## Proof

Let $R$ contain the four-entry rows whose first and last triples both have sums in $S$. These are necessary row tests since each row lies in at least one window. Vertices are ordered pairs $(a,b)$ of rows in $R$. An edge to $(b,c)$ exists when all four column triples have sums in $S$ and for $i=0,1$ both

$$
a_i+b_{i+1}+c_{i+2},\qquad c_i+b_{i+1}+a_{i+2}
$$

lie outside $S$. These four tests check exactly the two diagonals of both windows. Every array corresponds to a unique walk of length $n$ with unrestricted endpoints, since each edge appends one row.

The [finite certificate](verify.py) enumerates 83 rows, 6889 pairs and 1515 edges. To compress the count, start with one class. At each round split each existing class by the multiset of destination classes reached in one step. This procedure terminates because every strict refinement increases the number of classes. The script obtains 114 classes and verifies that the edge counts to every destination class are constant within each source class. Let $T$ be the resulting matrix of those counts. For any vector of walk counts, summing extended walks by destination class therefore gives exactly the same totals as multiplying the class totals by $T$.

Let $u$ list the initial class sizes as a row and $w$ be the all-ones column. Thus $a_n=uT^nw$ for positive $n$. The coefficient of degree $42+j$ of $Q(x)\sum_{n\ge1}a_nx^n$ is

$$
uT^8\left(\sum_{i=0}^{34}q_i T^{34-i}\right)T^jw.
$$

Exact evaluation in the script gives zero for $0\le j<114$. By Cayley–Hamilton every higher power is a linear combination of the first 114 powers. This proves vanishing in every degree from 42 onwards. The script also multiplies out the factors of $Q$, checks the coefficients against the empirical recurrence, and produces the polynomial $P=Q\sum_{n\ge1}a_nx^n$ of degree 41 with leading coefficient $-440$.

The Euclidean algorithm on $P,Q$ modulo 13 gives gcd 1 and the degree of $Q$ survives reduction. A common primitive integral factor of positive degree would retain its degree and divide both reductions. Thus $P,Q$ are coprime over the rationals by Gauss's lemma. Every eventual recurrence of the stated type must have recurrence polynomial divisible by $Q$, proving minimality.

Finally $1-2x-3x^2-x^3$ has a simple real root $\rho$ between zero and $1/3$ by monotonicity and the endpoint signs. Any root of modulus at most $\rho$ must realize equality in the triangle inequality for $2x+3x^2+x^3=1$, forcing $x=\rho$. For each other factor the sum of absolute values of nonconstant terms at $1/3$ is strictly below one, as also checked by the script. Hence $\rho$ is the unique dominant pole. Coprimality gives a nonzero leading term $K\rho^{-n}$ by partial fractions, implying the claimed limiting ratio.

## Source and scope

R. H. Hardin's [A252508](https://oeis.org/A252508) dates to 18 December 2014. Its recurrence is explicitly marked empirical. The sequence belongs to the wider table [A252514](https://oeis.org/A252514). On 10 December 2026, searches by identifier and window restrictions, including [Left to Solve issues and pull requests](https://github.com/lefttosolve2/open-math-agents/issues?q=A252508), revealed no prior proof of this specific recurrence. This search cannot establish priority. The proof is confined to four columns.

Run `python3 verify.py` with assertions enabled. All computations use exact integers and standard-library routines.
