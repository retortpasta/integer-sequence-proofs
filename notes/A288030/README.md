# Sharp recurrence orders for minimal edge covers of rectangular grids

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a288030) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Problem and result

Let $a_k(n)$ count the inclusion-minimal edge covers of $P_k\square P_n$. The grid has labeled vertices, and $a_k(0)=1$ for the empty grid. For any $k\ge1$ put

$$
d_k=\frac{3^k+3^{\lceil k/2\rceil}}2.
$$

We prove that the least order of an eventual homogeneous linear recurrence with rational constant coefficients is $d_k$ for $1\le k\le6$. In particular the order at width six is **378**. This explicitly certifies width six. Sharpness through at least five is reported in [OEIS A288025](https://oeis.org/A288025).

The empirical width-three series in [A288030](https://oeis.org/A288030) is exactly $\sum_{n\ge0}a_3(n)x^n=P(x)/Q(x)$, where

$$
\begin{aligned}
P(x)={}&1-2x-3x^2-21x^3+12x^4+5x^5+43x^6-16x^7\\
&-30x^8-34x^9+42x^{10}-5x^{11}+5x^{12}-3x^{13}-x^{14}-x^{15},\\
Q(x)={}&1-3x-6x^2-35x^3+7x^4-15x^5+55x^6-31x^7\\
&-36x^8-36x^9+124x^{10}+8x^{12}-32x^{13}-x^{14}\\
&-9x^{15}+2x^{16}+2x^{17}+x^{18}.
\end{aligned}
$$

In particular $\sum_{j=0}^{18}[x^j]Q(x)\,a_3(n-j)=0$ for $n\ge18$. Here and below a coefficient extraction applies to the polynomial immediately following it.

## Transfer from local degrees

Every vertex must meet an edge in the cover. A chosen edge can be deleted precisely if both endpoints have chosen degree at least two. Hence the local conditions are positive degrees and absence of a chosen edge joining two vertices of degree at least two. Testing single deletions suffices since covering is monotone.

Sweep from left to right. A cut has a word of $k$ symbols. A zero means the horizontal edge at this row is absent. A one means it is present and the finished endpoint has degree one. A two means it is present and the finished endpoint has degree at least two.

Given a word $s$, choose bits $v_1,\dots,v_{k-1}$ for the vertical edges of the new column, with $v_0=v_k=0$, and bits $h_1,\dots,h_k$ for the next horizontal edges. Compute

$$
d_i=[s_i\ne0]+v_{i-1}+v_i+h_i.
$$

Reject if any $d_i=0$, if $s_i=2$ with $d_i\ge2$, or if $v_i=1$ and both $d_i,d_{i+1}\ge2$. Otherwise emit $t_i=h_i\min(2,d_i)$. Each vertex is tested once, and each chosen edge is tested as soon as its later endpoint is processed. Starting and ending at the zero word thus counts precisely the required covers, each once.

Reversal of row order bijects transitions to corresponding transitions between reversed states. Use the smaller of each word and its reversal as its representative, adding the multiplicities of all outgoing choices leading to the same target orbit. This preserves counts between the zero words. The number of orbits is $d_k$ because $3^{\lceil k/2\rceil}$ words are palindromes. With the resulting matrix $M$ and the unit vector $e$ at zero, $a_k(n)=e^TM^ne$. Cayley–Hamilton gives the upper bound for every width.

## Finite certificates

For width three the verifier generates $a_3(0),\dots,a_3(35)$ directly from the transfer. Multiplication by $Q$ gives the coefficients of $P$ through degree 15 and zeros from 16 to 35. For $n\ge18$ the residual is

$$
e^TM^{n-18}\left(\sum_{j=0}^{18}q_jM^{18-j}\right)e,\qquad q_j=[x^j]Q.
$$

Its first 18 terms vanish and it satisfies the characteristic recurrence of the 18-dimensional matrix. This proves the series at all lengths.

For each width take $d=d_k$ and form the shifted Hankel matrix $H=(a_k(1+i+j))_{0\le i,j<d}$. The verifier obtains the following determinants by modular row reduction.

| Width | Order bound | Determinant modulo 1009 |
|---|---:|---:|
| 1 | 3 | 1008 |
| 2 | 6 | 32 |
| 3 | 18 | 631 |
| 4 | 45 | 242 |
| 5 | 135 | 80 |
| 6 | 378 | 874 |

In particular $H$ is invertible over the rationals. It factors as $RMC$ with rows of $R$ given by $e^TM^i$ and columns of $C$ by $M^je$. All three square factors are therefore invertible. Replacing the shift 1 by any positive $s$ gives $RM^sC$, still invertible. Any eventual recurrence of order less than $d$ would force a dependence of the columns for all sufficiently large shifts, a contradiction. The positive shift matters because it excludes a rank contribution confined to the initial terms.

## Reproduction and scope

Run **python3 verify.py** using Python 3.9 or later. It constructs the transfers by the bit choices above, verifies the polynomial certificate over the integers, computes the six determinants modulo a prime, and cross-checks width three through length three by direct enumeration of edge subsets.

Andrew Howroyd introduced [A288030](https://oeis.org/A288030) on 4 June 2017. Colin Barker gave the empirical generating function on 16 June 2017. Howroyd's 29 July 2026 comment on [A288025](https://oeis.org/A288025) already gives the general bound [A032120](https://oeis.org/A032120) and states sharpness through at least width five. This note supplies explicit certificates, including the next width. Searches on 10 December 2026 by OEIS identifiers, minimal grid edge covers and recurrence order, including GitHub issues and pull requests and indexed proof projects, located no prior width-six certificate. This does not establish priority. Sharpness beyond six is left open here.
