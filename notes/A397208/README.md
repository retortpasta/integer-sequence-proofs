# A density-one constant for a prime representation count

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a397208) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## The prediction

For prime $p$ let $R(p)$ count primes $q<p$ for which $(p+q)/4$ is an integer prime. The formula section of [OEIS A397208](https://oeis.org/A397208) proposes the heuristic asymptotic $R(p)\sim 0.39p/(\log p)^2$. We disprove that prediction by computing the moments of the normalized counts.

**Theorem.** Put

$$
C_2=\prod_{\ell>2\ \mathrm{prime}}\left(1-\frac1{(\ell-1)^2}\right),
\qquad c=C_2/2,\qquad Y(p)=R(p)(\log p)^2/p.
$$

For each fixed positive integer $h$,

$$
\lim_{X\to\infty}\frac1{\pi(X)}\sum_{p\le X}|Y(p)-c|^h=0,
$$

where the sum is over primes and $\pi(X)$ counts them. In particular, for every $\varepsilon>0$ the proportion of primes with $|Y(p)-c|>\varepsilon$ tends to zero. This contradicts the proposed pointwise limit since already the factor at three gives $c\le3/8<0.39$. A finite product with a rigorous tail estimate gives $0.3300<c<0.3301$.

## Counting powers by linear forms

Fix $k\ge1$. The moment $\sum_{p\le X}R(p)^k$ counts ordered integer tuples $(p,r_1,\ldots,r_k)$ in the region

$$
0<p\le X,\qquad p/4<r_i<p/2
$$

for which all $2k+1$ forms

$$
p,\quad r_i,\quad 4r_i-p\quad (1\le i\le k)
$$

are prime. Repeated choices of $r_i$ are allowed. This region is convex with volume $X^{k+1}/(4^k(k+1))$. Changing its boundary convention affects at most $O_k(X^k)$ tuples.

We use [Green and Tao, Linear equations in primes](https://annals.math.princeton.edu/2010/171-3/p08), [Corollary 1.7 of the preprint](https://arxiv.org/pdf/math/0606088). The unconditional case of complexity at most two suffices. In fact our system has complexity at most one. For any chosen form, split the others into two classes such that neither linear span contains that form.

- For $p$, put all $r_i$ in one class and all $4r_i-p$ in the other. To cancel every $r_i$ in the second class one must use all zero coefficients.
- For $r_i$, isolate $4r_i-p$ and put all remaining forms together. They omit $r_i$. For $4r_i-p$, isolate $r_i$ instead.

These linear span exclusions also give the required affine span exclusions. All coefficients are fixed for fixed $k$. The theorem therefore gives the count to leading order as the volume divided by $(\log X)^{2k+1}$ times the local factors. Equivalently, to pass from the von Mangoldt version, tuples with a form below $X/(\log X)^{2k+3}$ number $O_k(X^{k+1}/(\log X)^{2k+3}+X^k)$ by fixing the other coordinates. Tuples with a form a higher prime power number $O_k(X^{k+1/2}\log X)$. Both contributions remain negligible after weighting by at most $(\log X)^{2k+1}$, and on the remaining tuples every logarithm is uniformly $(1+o(1))\log X$.

## Local factors and raw moments

For an odd prime $\ell$ there are $\ell-1$ choices for a nonzero $p$ modulo $\ell$. Each $r_i$ must avoid $0$ and $p/4$, leaving $\ell-2$ choices. Dividing by the unrestricted residue count and normalizing for the prime densities gives

$$
\frac{(\ell-1)(\ell-2)^k}{\ell^{k+1}}
\left(\frac{\ell}{\ell-1}\right)^{2k+1}
=\left(1-\frac1{(\ell-1)^2}\right)^k.
$$

At two, all $k+1$ variables must be odd, which automatically makes $4r_i-p$ odd. The local factor is $2^k$. Their product is $(2C_2)^k$, positive by absolute convergence. Consequently

$$
M_k(X)=\sum_{p\le X}R(p)^k
\sim \frac{c^k}{k+1}\frac{X^{k+1}}{(\log X)^{2k+1}}.
$$

## Normalization and concentration

Apply partial summation with $w(x)=(\log x)^{2k}/x^k$. The sum of $Y(p)^k$ is

$$
w(X)M_k(X)-\int_2^X w'(x)M_k(x)\,dx.
$$

The endpoint is asymptotic to $c^k X/((k+1)\log X)$. Since $-w'(x)=k(1-2/\log x)w(x)/x$, the integral with the minus sign contributes asymptotically $k$ times the endpoint, using $\int_2^X dx/\log x\sim X/\log X$. Thus the prime number theorem gives the limiting $k$th normalized moment $c^k$. The zeroth moment is one. Expanding $(Y-c)^{2h}$ by the binomial theorem gives limiting mean $(c-c)^{2h}=0$. Cauchy–Schwarz then proves the asserted absolute moment bound. The density statement follows by Markov's inequality.

## Scope, sources and verification

The result corrects the coefficient in the heuristic and establishes concentration over primes. It leaves open a pointwise asymptotic with the corrected constant, the full list of zero inputs, and occurrence of every nonnegative count. On 10 December 2026, an identifier and formula search including Left to Solve issues and pull requests found [a statement](https://github.com/lefttosolve2/open-math-agents/pull/12668) and [a reduction](https://github.com/lefttosolve2/open-math-agents/pull/184566) for the two separate zero and occurrence questions. This argument is an application of the existing prime-pattern theorem. No priority claim is made for that application.

`python3 verify.py` enumerates the two representations for all 1,229 primes through 10,000 and enumerates the local factors for the first six primes and $k=1,2,3$. To bound the constant it takes the exact product through 10,000. The omitted product lies between $1-\sum_{m\ge10000}1/m^2\ge1-1/9999$ and one.
