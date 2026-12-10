# Why a period of four disappears from five-bead bracelets

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a209346) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Statement

Label a cycle of five beads with integers from $-n$ to $n$. Require the labels to sum to zero and forbid three cyclically consecutive equal labels. Count modulo both rotations and reflections, as in [OEIS A209346](https://oeis.org/A209346). For the number $a_n$ of resulting bracelets, we prove

$$
\sum_{n\ge1} a_n x^n =
\frac{x(5+30x+60x^2+85x^3+63x^4+28x^5+4x^6+x^7)}
{(1-x)^5(1+x)^2(1+x+x^2)}.
$$

This proves both empirical formulas in the entry. The least quasipolynomial period is six and the minimal eventual homogeneous constant-coefficient recurrence has order nine. Separate cases of the symmetry calculation involve a period of four which cancels exactly.

## Labeled cycles

Take $n\ge0$. Temporarily allow all runs. Shifting labels by $n$ reduces the count to five entries from 0 to $2n$ summing to $5n$. Inclusion-exclusion on the upper bound gives

$$
T=\binom{5n+4}{4}-5\binom{3n+3}{4}+10\binom{n+2}{4},
$$

where a binomial with smaller nonnegative upper argument is zero. Three entries cannot all exceed $2n$.

Fix three consecutive labels equal to $v$. The last two must sum to $-3v$, giving $2n+1-3|v|$ choices when $|v|\le h=\lfloor2n/3\rfloor$ and none otherwise. The number for that fixed triple is

$$
U=(2h+1)(2n+1)-3h(h+1).
$$

The count for a specified four consecutive labels equal to $v$ is $V=2\lfloor n/4\rfloor+1$, since the fifth is $-4v$. Summing over the five possible starting points for each length, $5U-5V$ counts every nonconstant invalid word once. Indeed a maximal run of length three contributes one triple, a run of length four contributes two triples and one quadruple, and there cannot be two distinct maximal runs of length at least three. The all-zero word contributes zero to the difference and is the only constant word of sum zero. Thus the number of admissible labeled words is $T-5U+5V-1$.

## Symmetry and cancellation

No admissible word is fixed by a nonidentity rotation, because five is prime. A reflection fixes words of the form $(x,y,z,z,y)$ with $x=-2(y+z)$. Without the run condition, setting $k=\lfloor n/2\rfloor$ gives

$$
F=\sum_{s=-k}^k(2n+1-|s|)=(2k+1)(2n+1)-k(k+1).
$$

The forbidden cases are $x=y$ or $y=z$. In the first case $(x,y,z)=(2v,2v,-3v)$, yielding $2\lfloor n/3\rfloor+1$ words. The second case gives $V$ words. Their intersection consists only of zeros. Thus a reflection fixes $F-2\lfloor n/3\rfloor-V$ valid words.

There are five reflections. Burnside's lemma cancels all contributions of $V$ and gives

$$
10a_n=T-1+5F-5\left(U+2\lfloor n/3\rfloor\right).
$$

In particular $a_0=0$. This also supplies an exact formula without a recurrence.

## Denominator and minimality

Substitution according to residues gives

$$
3\left(U+2\lfloor n/3\rfloor\right)=4n^2+6n+
\begin{cases}
3 & 3\mid n,\\
-1 & 3\nmid n,
\end{cases}
$$

$$
4F=7n^2+\begin{cases}
10n+4 & n\text{ even},\\
4n+1 & n\text{ odd}.
\end{cases}
$$

Thus $a_n$ is a degree-four polynomial plus a linear polynomial times $(-1)^n$ and a period-three term. For a degree-$d$ polynomial $p$, multiplying $\sum_{n\ge0}p(n)x^n$ by $(1-x)^{d+1}$ takes finite differences and leaves a polynomial of degree at most $d$. Substituting $-x$ handles the alternating part. The period-three part has denominator $1-x^3$. The displayed common denominator therefore leaves a numerator of degree at most eight. Its coefficients are determined by the counts through $n=8$,

$$
(0,5,40,145,400,883,1724,3045,5026).
$$

Multiplication yields the claimed numerator. The denominator's coefficients in increasing powers are $(1,-2,-1,3,1,-1,-3,1,2,-1)$, giving the stated OEIS recurrence from $n=10$ using only positive indices.

The numerator has values 276 and 12 at 1 and $-1$ respectively. Its coefficient sums by exponent modulo three are $(88,94,94)$, so it has value $-6$ at either primitive cube root of unity. Thus the denominator is reduced. Every eventual recurrence polynomial is divisible by it, proving the minimal order. Any quasipolynomial of period $d$ has poles only at $d$-th roots of unity by grouping terms by residue. The poles at both orders two and three require a multiple of six, while the preceding formulas exhibit period six.

## Source and verification

R. H. Hardin introduced [A209346](https://oeis.org/A209346) on 6 March 2012 as a row of [A209344](https://oeis.org/A209344). It marks the recurrence empirical and credits the empirical generating function to Colin Barker on 9 July 2018. A search on 10 December 2026 for the sequence, signed bracelets with no triple run, and [Left to Solve issues and pull requests](https://github.com/lefttosolve2/open-math-agents/issues?q=A209346) found no prior proof of the displayed formula. This check cannot establish priority. Both the run condition and reflection equivalence matter here.

Run `python3 verify.py` with assertions enabled to check all finite polynomial calculations. The script also independently enumerates and canonicalizes complete dihedral orbits for $0\le n\le6$.
