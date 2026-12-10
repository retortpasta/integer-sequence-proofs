# Binary rectangles with monotone adjacent pair sums

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a204651) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

Let $T(n,k)$ count binary $(n+1)\times(k+1)$ arrays in which horizontal adjacent pair sums do not decrease down a column of pairs, and vertical adjacent pair sums do not decrease across a row of pairs.

R. H. Hardin's [A204651](https://oeis.org/A204651) (17 January 2012) lists empirical recurrences. The general line uses the running index $k$ in the exponent. We fix $n$ and use $n+2$ there, as required by the displayed rows 3 and 4. We prove this fixed-row interpretation.

## Theorem

For $n\ge3$, write $D_n(z)=(1+z)(1-z)^{n+2}$. Then

$$
D_n(z)\sum_{k\ge1}T(n,k)z^k
$$

is a polynomial of degree at most $2n+1$. This gives the proposed recurrence for every $k>2n+1$. For $n=2$ use $D_3$ and degree at most 6. For $n=1$ the denominator is $1-2z+z^3$ and the numerator is $8z-4z^3$.

## Classifying columns

Put $h=n+1$. Column $x$ may precede $y$ exactly when, for each consecutive pair of positions,

$$
y_{i+1}\ge x_i+|x_{i+1}-y_i|.
$$

This is the maximum of the two lower bounds from the pair sums. In particular $x_i=1$ forces $y_i=x_{i+1}$ and $y_{i+1}=1$. Reversal of both words with complementation and exchange of their order preserves the rule.

The four-state transition rows for $h=2$, in binary order, are 1101, 0111, 0100, 0001. Summing the entries of $(I-zG)^{-1}-I$ for this matrix $G$ gives the stated first row. For $h=3$ we use the direct eight-state certificate at the end of the proof. In the structural argument assume $h\ge4$ and put $H=h-2$.

A column with a successor cannot contain 110, by the forced rule. A column with a predecessor cannot contain 100 by symmetry. Thus every interior column is either a sorted word $S_j=0^{h-j}1^j$, or

$$
W(a,c)=0^a(10)^b1^c,\qquad b\ge1,\quad a+c+2b=h.
$$

Indeed, after the first 1 the word must alternate up to its last 0. Write $f(t)=|t-1|$. The transitions between these interior types are exactly

- $S_j$ to $S_r$ for $r\ge j$.
- $S_1$ to $W(H,0)$ and $W(0,H)$ to $S_{h-1}$.
- $W(a,c)$ to $W(a',c')$ if $a'=f(a)$ and $c=f(c')$.

Here is a direct check. For a sorted input with at least two trailing ones the output ends with at least as many ones and the preceding segment is sorted. The all-zero input allows only sorted outputs. For $S_1$ the first $h-1$ output positions are sorted. An unsorted interior output must end with 10 and its preceding bits must be zero to avoid 110. Reversal and complementation give the other mixed transition.

For $W(a,c)$ every 10 forces 01 below it in the next column. If $a>0$ the bit just before these forced pairs must be 1 by the inequality, and any earlier bits must be zero by monotonicity there and exclusion of 110. If $a=0$ the output starts with 01. At the other end, a tail of at least two ones forces the same ones in the output. A single trailing 1 allows either last bit, and an empty tail has no remaining bit. Substitution in the inequality confirms all these options. Retaining unsorted outputs gives exactly the stated rule for $a',c'$.

## Counting the middle segment

The contribution of $k=1$ has degree one. For $k\ge2$ consider the $k-1$ interior columns. The arrays with all these columns sorted contribute

$$
z^2 p^{\mathsf T}(I-zU)^{-1}q,
$$

where $p,q$ count arbitrary predecessors and successors of each sorted type and $U_{jr}=[j\le r]$. Since $U$ is triangular with unit diagonal, the denominator divides $(1-z)^{h+1}$ and the expression grows at most linearly at infinity.

Otherwise there is a single uninterrupted segment of unsorted interior columns, since the exit index $h-1$ is larger than the entry index 1. Suppose there are $t$ transitions in that segment. Fix the first leading-zero count $a$ and last trailing-one count $b$, each from 0 to $H$. The only possible segment consists of

$$
W(f^s(a), f^{t-s}(b)),\qquad 0\le s\le t.
$$

It exists precisely when every displayed word has admissible parameters, meaning their sum is at most $H$ and has parity $H$.

Write $I(a,c)$ for the number of arbitrary predecessors of $W(a,c)$. By symmetry the successor count is $I(c,a)$. For a valid segment define

$$
g_t=I(a,f^t(b)) I(b,f^t(a)),
$$

and use zero for invalid segments. Its contribution, summed over $t$ for fixed $a,b$, is

$$
z^2(1-z)^{-2[a=H]-2[b=H]}\sum_{t\ge0}g_tz^t.
$$

Indeed a sorted prefix of interior columns is possible only at $a=H$, when $W(H,0)$ has the unique predecessor $S_1$ even among arbitrary words. This follows from the inequality since all output positions except the penultimate one are zero, forcing all input bits except the last to zero and the last to one. All earlier columns are $S_0$ or $S_1$ in order. Adding $r$ columns before this mandatory predecessor gives $r+1$ choices. This accounts for the squared factor, and the terminal argument is symmetric.

## Bounding the numerator

For $t\ge L=\max(0,a-1,b-1)$, $g_t$ depends only on the parity of $t$. To see this, both endpoint iterates $f^t(a),f^t(b)$ lie in $\{0,1\}$ and alternate. The sum of parameters has constant parity throughout the segment. If the parity is correct, every sum is at most $H$. When both iterates are still decreasing the sum is $a+b-t$ and cannot exceed $H+1$, with equality excluded by parity. When at least one iterate has reached 0 or 1 the same bound holds since the other is at most $H$. Hence all validity tests and endpoint counts are periodic from $L$.

Consequently the series for $g_t$ has denominator dividing $1-z^2$ and grows as $O(z^{L-1})$ at infinity, by separating its finite prefix and periodic tail. The overall denominator divides

$$
(1+z)(1-z)^{\max(h+1,5)}.
$$

For $h\ge4$ and neither endpoint equal to $H$, $L\le H-2$, giving growth at most $O(z^{H-1})$ after the prefactor. When an endpoint equals $H$, $L\le H-1$ and at least two more powers are saved by the squared factor. The other contributions grow at most linearly. Thus the numerator degree is at most $(h+2)+(H-1)=2n+1$. For $h=3$ the entry word 010 has the extra predecessor 101, so we handle it separately. Direct summation of the eight-state transfer gives the numerator

$$
16z-32z^2+8z^3+26z^4-23z^5+6z^6
$$

over $(1+z)(1-z)^5$. The verifier certifies that small case by Cayley–Hamilton. Indeed the residuals at indices 7 through 14 are all zero. From index 7 on each residual is a fixed linear functional of the transition matrix raised to the index minus seven, so these eight checks suffice.

## Checks and prior work

Run `python3 verify.py`. The program constructs the graph directly from the two inequalities, checks the structural rules and checks the recurrences at small widths. A state-count bound makes the small-case certificates exact.

A search on 10 December 2026 by identifier and pair-sum description, including the issues and pull requests of [Left to Solve](https://github.com/lefttosolve2/open-math-agents), found prior work on individual rows, including [A204648](https://lefttosolve.com/p/oeis-a204648). The result here addresses the parameterized empirical statement. The search found no prior proof covering all rows. Priority is unverified.
