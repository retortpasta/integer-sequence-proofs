# The growth exponent of a self-describing array of gnomons

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a376181) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Question and result

[Bryle Morga's A376181](https://oeis.org/A376181), dated 14 September 2024, starts with the cell $1$. At step $k\ge2$, enlarge the upper-left square by a border of width $a(k-1)$ filled with the label $k$. The sequence $a$ reads the finished array by antidiagonals. The entry suggests a power law for the average, a different empirical exponent near $0.387$ for the running maximum, and possible nonconvergence of the individual logarithmic exponents.

**Theorem.** Put $\beta=\sqrt3-1$, $c=\beta/2$ and

$$
J=2\int_{1/2}^1u^\beta\,du,\qquad C=\frac{2^{1+c}J}{2+\beta},
\qquad A=C^{1/(1+\beta)}.
$$

Then

$$
\frac1n\sum_{i=1}^n a(i)\sim A n^c,\qquad
\max_{i<n}a(i)\sim 2^c A^{-\beta}n^c,\qquad
\lim_{n\to\infty}\frac{\log a(n)}{\log n}=c.
$$

The constants for the mean and maximum are approximately $0.854427$ and $1.446112$. The fluctuations persist after division by $n^c$.

## Inverting the side lengths

Let $S(m)=1+\sum_{i=1}^m a(i)$, the side through label $m+1$. For a cell with one-based coordinates $(i,j)$ the label is $B(\max(i,j))$, where

$$
B(r)=\min\{k\ge1:S(k-1)\ge r\}.
$$

The construction is causal because $S(k-2)\ge k-1$ before constructing label $k$, and the first $k-1$ cells lie in that square. The label function has $B(r)\le r$. On diagonal $d=i+j-1$ we have $d/2\le r=\max(i,j)\le d$. Thus the radius $r_h$ at position $h$ satisfies $\sqrt h/2\le r_h\le 3\sqrt h$ and $r_h<h$ for $h\ge3$.

We first prove $S(m)$ is bounded above and below by positive multiples of $m^p$, where $p=1+c=1/\beta$. Induct on $m$ with bounds $L^{-1}m^p\le S(m)\le Lm^p$, taking $L$ large enough to start at $m=1,2$. For $h\le m$, $m\ge3$, set $k=B(r_h)$. Then $k\le r_h<m$ and, when $k\ge2$, $S(k-2)< r_h\le S(k-1)$. The inductive bounds, with $k=1,2$ checked directly as needed, give

$$
L^{-\beta}r_h^\beta\le a(h)\le 2+L^\beta r_h^\beta.
$$

Summing yields $S(m)\ge 2^{-\beta}L^{-\beta}m^p/p$ and $S(m)\le(3+3^\beta L^\beta)m^p$. Since $\beta<1$, one fixed sufficiently large $L$ closes both inequalities.

## A contracting pair of bounds

Write $\ell=\liminf S(m)/m^p$ and $U=\limsup S(m)/m^p$. The preceding bounds give $0<\ell\le U<\infty$. Inverting the inequalities with $\ell-\varepsilon$ and $U+\varepsilon$ in place of $L^{-1}$ and $L$, then letting $\varepsilon$ decrease to zero, gives

$$
U^{-\beta}\le\liminf B(r)/r^\beta
\le\limsup B(r)/r^\beta\le\ell^{-\beta}.
$$

Indeed $B(r)\to\infty$, so the additive shifts by one or two have no asymptotic effect.

The radius sum along diagonal $d$ is

$$
\sum_{i=1}^d \max(i,d+1-i)^\beta\sim Jd^{1+\beta}
$$

by Riemann summation. Summing through diagonal $D$ gives $JD^{2+\beta}/(2+\beta)$ to leading order. A partial next diagonal contributes only $O(D^{1+\beta})$. Since there are $D(D+1)/2$ cells in the complete diagonals, we obtain $\sum_{h\le n}r_h^\beta\sim Cn^p$. Applying the inverse bounds to this sum gives

$$
\ell\ge C U^{-\beta},\qquad U\le C\ell^{-\beta}.
$$

Hence $U/\ell\le (U/\ell)^\beta$. The ratio must equal one and the common value is $A$. This proves the mean formula and, by inversion, $B(r)\sim A^{-\beta}r^\beta$.

## Reading individual cells

The largest radius before position $n$ is asymptotic to $\sqrt{2n}$, by the endpoints of consecutive complete diagonals. Monotonicity of $B$ proves the maximum formula. Every individual $r_n$ is between positive constant multiples of $\sqrt n$, which proves the logarithmic limit. The middle and endpoints of diagonals respectively attain the two extreme limits

$$
\liminf a(n)/n^c=2^{-c}A^{-\beta},\qquad
\limsup a(n)/n^c=2^c A^{-\beta}.
$$

Thus the two different numerical exponents suggested by finite data collapse to one, while the range of normalized values has positive width.

## Checks and status

`python3 verify.py` compares explicit border filling with inverse side lookup on 45,150 cells, checks side endpoints and reports finite ratios. The analytic argument establishes the limits. Searches on 10 December 2026 for A376181 and its gnomon growth law, including the Left to Solve issue and pull request records, located no earlier solution. This observation establishes neither priority nor peer review.
