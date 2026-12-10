# The first two poles for involutions avoiding 4321 and 4231

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a399659) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/main.pdf)

## Question and scope

For the number $a_n$ of involutions of length $n$ avoiding 4321 and 4231, [OEIS A399659](https://oeis.org/A399659) records Anthony Guttmann's October 2026 numerical prediction of two leading simple poles and a two-term coefficient estimate. Here we certify the poles, give an exponentially smaller remainder, and correct the amplitudes in that estimate. We treat the decimal values as numerical estimates.

We use the continued fraction of M. Barnabei, N. Castronuovo and M. Silimbani, [*Involutions avoiding 4321 and another pattern of length four*](https://arxiv.org/abs/2609.39952) (2026), as recorded in the [OEIS formula](https://oeis.org/A399659/internal). A different question, non-D-finiteness, is already addressed by the Left to Solve submissions [H1](https://github.com/lefttosolve2/open-math-agents/pull/162405), [H2](https://github.com/lefttosolve2/open-math-agents/pull/157352), [H3](https://github.com/lefttosolve2/open-math-agents/pull/156449) and the [assembled proof](https://github.com/lefttosolve2/open-math-agents/pull/221838). We claim no priority there. Searches on 10 December 2026 for the sequence, pattern pair and numerical growth rates did not identify a prior certification of the two-term estimate. That search cannot establish priority.

## Theorem

In the closed disk $|x|\le 47/100$, the continuation of $F(x)=\sum a_n x^n$ has exactly two poles. Both are simple and positive. Writing them as $1/\mu_i$ in increasing order, we have

$$
a_n=C_1\mu_1^n+C_2\mu_2^n+O((100/47)^n).
$$

Each entry below is a **lower endpoint** of an open interval of width $10^{-18}$ containing the exact constant.

| $i$ | $\mu_i$ | $C_i$ |
|---|---:|---:|
| 1 | 2.348237562773644152 | 0.162428159393913312 |
| 2 | 2.148098553216584148 | 0.029910861582238064 |

The OEIS estimates 0.06917024 and 0.014 agree to their indicated precision with $C_i/\mu_i$, the negatives of the residues in the $x$ variable. Going from residues to coefficient amplitudes requires the factor $\mu_i$.

## Proof

Put $x=x(s)=s/(1+s^2)$ and take the inverse branch with $s(0)=0$. Set

$$
b_0=1-s^2-s,\qquad b_j=(1-s^2)^2-s^{2j+1}(1+s^2)\quad(j\ge1).
$$

The cited fraction reads $F(x(s))=(1-s^4)/d_0$, with $d_j=b_j-s^{4j+6}/d_{j+1}$.

### 1. Bounding the infinite tail

For $|s|\le R=71/100$ and $j\ge5$, the map $v\mapsto b_j-s^{4j+6}/v$ preserves $1/5\le |v|\le3$. Indeed the lower and upper bounds are respectively

$$
(1-R^2)^2-R^{11}(1+R^2)-5R^{26}>1/5,
\qquad
(1+R^2)^2+R^{11}(1+R^2)+5R^{26}<3.
$$

Its Lipschitz constant there is at most $25R^{26}<1$ by subtraction of reciprocals. Thus truncations ending with $v=1$ converge uniformly for each fixed tail index, by a geometric Cauchy bound. The resulting tails are holomorphic in the disk and continuous up to its boundary. In particular $|s^{22}/d_5|<1/300$. On $|s|\le0.70$, Cauchy's estimate also gives $|d_{24}'|\le300$.

### 2. Counting all possible poles

Use the leading determinants $P_{-1}=1$, $P_0=b_0$ and $P_j=b_jP_{j-1}-s^{4j+2}P_{j-2}$ for $1\le j\le4$. Elimination gives the exact denominator

$$
D=P_4-(s^{22}/d_5)P_3.
$$

Indeed, take the tridiagonal matrix on indices 0 through 4 with diagonal $b_j$, the last entry reduced by $s^{22}/d_5$, and entries $s^{2j+3}$ between $j$ and $j+1$ in both directions. Its determinant is $D$ and its inverse corner is $1/d_0$, first as germs at zero and hence meromorphically. Thus the only possible poles arise from zeros of $D$.

The accompanying [integer certificate](verify.py) checks

$$
90000|P_4(s)|^2-|P_3(s)|^2>0\quad (|s|=R),
\qquad
\#\{P_4=0,\ |s|<R\}=2
$$

with multiplicities. The first inequality gives $|D-P_4|<|P_4|$ on the circle, so Rouché's theorem gives two zeros for $D$ as well. Here are the certificate details.

1. Let $a(z),b(z)$ be $100^{34}$ times $P_3(Rz),P_4(Rz)$. For $|z|=1$, each squared modulus is the sum of squared coefficients plus twice the lag-$k$ autocorrelation multiplied by $T_k(2u-1)$, summed over positive lags. Here $u=(1+\Re z)/2$ and $T_k$ is the Chebyshev polynomial. Convert the resulting difference $h(u)=\sum h_j u^j$ to degree-$m$ Bernstein coefficients $\sum_{j\le i} h_j\binom{i}{j}/\binom{m}{j}$. Midpoint subdivision by repeated averaging gives four intervals on each of which every coefficient is positive. The Bernstein basis is nonnegative and sums to one.
2. For the root count, start at $p=b$. Denote its constant and leading coefficients by $f,l$ and its reversal by $p^*$. Since $|p^*|=|p|$ on the unit circle, Rouché preserves the count on replacing $p$ by $fp-lp^*$ if $|f|>|l|$, or by $lp-fp^*$ if $|l|>|f|$. Each new polynomial remains nonzero on the circle. In the second case remove one factor $z$ and record a root. Both steps reduce the stored degree by one. The test has no ties and records two roots. Positive common integer factors are discarded.

### 3. Isolation and coefficients

The same script uses the following lower endpoints for two real intervals of width $10^{-26}$.

| $i$ | Lower endpoint for $s_i$ |
|---|---:|
| 1 | 0.55885061805860623021553361 |
| 2 | 0.68215407558792298156180889 |

Starting with $d_{24}\in[1/5,3]$ (real and positive by continuity from zero) and $d'_{24}\in[-300,300]$, propagate the recurrence and its derivative down through index zero. Explicitly, for $m=4j+6$,

$$
d'_j=b'_j-ms^{m-1}/d_{j+1}+s^m d'_{j+1}/d_{j+1}^2.
$$

All operations use integers with outward rounding on a $10^{-55}$ grid. The computed enclosures exclude zero in every divisor on each interval, and $d_0$ has opposite signs at the endpoints. Each interval therefore contains a genuine pole, since $1-s^4$ is nonzero. The denominator count makes both poles simple and excludes all others in the disk.

The inverse $s(x)=(1-\sqrt{1-4x^2})/(2x)$ has nonnegative Taylor coefficients. Hence $|s(x)|\le s(0.47)<R$ throughout the required disk, since $x(R)>0.47$. Both poles map into its interior by the tabulated rates. At $x_i=x(s_i)$ the negative residue divided by $x_i$ gives

$$
\mu_i=(1+s_i^2)/s_i,\qquad
C_i=-\frac{(1-s_i^4)x'(s_i)}{x_i d'_0(s_i)}
=-\frac{(1-s_i^2)^2}{s_i d'_0(s_i)}.
$$

The interval test checks the bounds in the theorem. Subtracting $\sum_i C_i/(1-\mu_i x)$ leaves a function holomorphic on a neighborhood of the closed disk. Cauchy's coefficient estimate proves the remainder. $\square$

## Reproduction

Run `python3 verify.py` in this directory with Python 3.9 or newer and assertions enabled. The finite certificate uses only the standard library. It relies on the published continued fraction and the analytic estimates proved above.
