# The mean of the least integer attaining an abundancy threshold

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Extended edition](https://github.com/retortpasta/oeis-a073348) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## A different scale of growth

Write $f(n)=\sigma(n)/n=\sum_{d\mid n}1/d$ and $a(n)=\min\{m\ge1:f(m)\ge f(n)\}$. In [OEIS A073348](https://oeis.org/A073348) Benoit Cloitre (23 August 2002) suggests a mean asymptotic to a constant times $\log X\log\log X$.

**Theorem.** The logarithm of the mean satisfies

$$
\log\left(\frac1X\sum_{n\le X}a(n)\right)
\sim\frac{\pi^2}{6}\frac{\log X}{(\log\log X)^2}.
$$

In particular the mean grows faster than every fixed power of $\log X$. The proof uses the prime number theorem with a classical remainder and positivity. All logarithms are natural.

The idea is to maximize $f(m)^s/m$. Near the maximizing prime cutoff, many choices of prime divisors carry similar weights. An upper estimate retains these choices in an Euler product. A lower estimate realizes them by disjoint families of integers up to $X$.

## 1. The maximizing integer

Use a real parameter $y\to\infty$ and put

$$
s=\frac{\log y}{\log(1+1/y)},\qquad
H(y)=\frac{y}{(\log y)^2},\qquad
h(x)=s\log(1+1/x)-\log x.
$$

Thus $s\sim y\log y$, $h(y)=0$, and $h$ is strictly decreasing. For each prime $p$ write $T_p(j)=f(p^j)^s/p^j$ for $j\ge0$. Then

$$
\frac{T_p(j)}{T_p(j-1)}
=\frac1p\left(1+\frac1{p+p^2+\cdots+p^j}\right)^s
\quad(j\ge1).
$$

The ratios decrease in $j$. Choose the largest maximizing exponent $b_p$ and put $M=\prod_p p^{b_p}$. Precisely the primes $p\le y$ occur, since the first ratio is $e^{h(p)}$. Multiplicativity gives

$$
\frac{f(m)^s}{m}\le \frac{f(M)^s}{M}=\prod_p T_p(b_p)
\quad\text{for every }m\ge1. \tag{1}
$$

For $b_p\ge1$, the last accepted ratio gives $p^{b_p}\le s/\log p$. Thus exponents greater than one occur only for $p\le\sqrt{s/\log2}$, and their total contribution beyond the first powers to $\log M$ is $O(\sqrt s\log s)$. Using the [prime number theorem with remainder](https://arxiv.org/abs/2204.01980), in the forms $\theta(y)=\sum_{p\le y}\log p=y+O(y/\log^5 y)$ and $\pi(y)=\operatorname{li}(y)+O(y/\log^5 y)$, gives

$$
\log M=y+O(y/\log^5 y). \tag{2}
$$

## 2. Primes close to the cutoff

Put $g(u)=\log(1+e^{-|u|})$. For each fixed $B>0$ let $W_B$ consist of primes with $|p-y|\le By/\log y$. We have

$$
\frac1{H(y)}\sum_{p\in W_B} g(h(p))
\longrightarrow \int_{-B}^B g(u)\,du. \tag{3}
$$

Indeed $h'(x)=-s/(x(x+1))-1/x$, so $h(y+uy/\log y)=-u+o(1)$ uniformly for bounded $u$. For any fixed interval $[a,b]$ of the rescaled variable $u$, the prime number theorem above gives $(b-a+o(1))H(y)$ primes in the corresponding interval. Riemann approximation proves (3).

We also have

$$
\sum_{y^{2/3}<p\le 2y}g(h(p))\sim D H(y),\qquad
D=\int_{\mathbb R}g(u)\,du=\frac{\pi^2}{6}. \tag{4}
$$

To control the tails, on $[y/2,2y]$ the magnitude of $h'$ is at least $c\log y/y$ for an absolute $c>0$. Each unit interval of the rescaled variable contains $O(H(y))$ primes uniformly by the same remainder estimate. Hence the contribution from $|u|>B$ in this range is $O(H(y)e^{-cB})$. Below $y/2$, monotonicity and $h(y/2)\sim\log y$ make the total $o(H(y))$. This proves (4) by letting $B$ grow after $y$. The integral is $2\sum_{j\ge1}(-1)^{j+1}/j^2$ by expansion on the positive half-line, with absolutely summable integrals, giving the displayed value.

## 3. A uniform upper bound

For fixed $s>0$, write $f(n)^s=\sum_{d\mid n}v(d)$ with multiplicative $v$ defined by $v(1)=1$ and $v(p^j)=f(p^j)^s-f(p^{j-1})^s$ for $j\ge1$. Since $v\ge0$,

$$
\frac1X\sum_{n\le X} f(n)^s
\le\sum_{d\ge1}\frac{v(d)}d
=\prod_p\left((1-1/p)\sum_{j\ge0}T_p(j)\right),
$$

where each local factor includes its own sum. The product converges for fixed $s$ by the large-prime bound below. Divide by the maximum in (1) and denote the resulting product by

$$
R(y)=\prod_p R_p,\qquad R_p=(1-1/p)\frac{\sum_{j\ge0}T_p(j)}{T_p(b_p)}.
$$

We claim $\log R(y)\le(D+o(1))H(y)$.

- For $p\le y^{2/3}$ each summand normalized by the maximum is at most one. After $j>\log_2(4s)$ successive ratios are at most $e^{1/4}/2<1$. These primes contribute at most $O(y^{2/3}\log\log y)$ to the logarithm.
- For $y^{2/3}<p\le2y$, every ratio from $j=2$ onward is at most $e^{s/p^2}/p\le2/p$ for large $y$. Hence $b_p\in\{0,1\}$ and $\log R_p=g(h(p))+O(1/p)$. The sum here is $(D+o(1))H(y)$ by (4).
- For $p>2y$, $b_p=0$ and $f(p^j)\le (1-1/p)^{-1}$. Thus $1\le R_p\le1+(e^{s/(p-1)}-1)/p$. Uniformly in this range $s/(p-1)\le0.6\log y$ for large $y$. Using $e^z-1\le ze^z$ for $z\ge0$ and summing over integers gives an upper bound $O(sy^{0.6}/y)=o(H(y))$ for this part of the logarithm.

For a large integer $k$ set $z=\log k$ and $y=z-z/(\log z)^3$. By (2), $M\le k$ and $\log(k/M)=o(H(z))$. If $a(n)>k$, then $f(n)>f(M)$. The moment estimate gives, uniformly in $X$,

$$
\frac{\#\{n\le X:a(n)>k\}}X
\le\frac{R(y)}M
\le \frac{\exp((D+o(1))H(\log k))}{k}. \tag{5}
$$

Here the error tends to zero with $k$. Since $a(n)\le n$, sum (5) over $k<X$, handling bounded $k$ trivially. For arbitrary $\varepsilon>0$ and all sufficiently large $k$ use $D+\varepsilon$ in the exponent and the eventual monotonicity of $H$. The resulting harmonic factor contributes $O(\log\log X)=o(H(\log X))$ after taking logarithms. This proves the upper limit $D$.

## 4. A matching lower bound at finite sample size

Fix $0<\eta<1$ and $B>0$, and choose $y=(1-\eta)\log X$. Starting from $M$, allow the exponent at each $p\in W_B$ to be chosen freely from zero and one. Call the resulting integers $m$. For large $y$ these are precisely the two choices analyzed in the middle range above. By (2) and $\#W_B=O_B(H(y))$, every choice satisfies

$$
\log m\le y+O_B(y/\log y),\qquad m\le X^{1-\eta/2}
$$

for sufficiently large $X$. For each such $m$, use its multiples $mr\le X$ with $r$ divisible by no prime of $W_B$. Different choices of $m$ give disjoint sets because the window exponents can be read from $mr$. Since $\sum_{p\in W_B}1/p=O_B(1/(\log y)^2)$, the union bound leaves at least $X/(2m)$ admissible multipliers for every $m$ when $X$ is large.

Divisibility gives $f(mr)\ge f(m)$, hence $a(mr)\ge a(m)$. Applying (1) to $a(m)$ and using $f(a(m))\ge f(m)$ gives $a(m)\ge M(f(m)/f(M))^s$. Therefore

$$
\frac1X\sum_{n\le X}a(n)
\ge\frac12\sum_m\frac{f(m)^s/m}{f(M)^s/M}
=\frac12\prod_{p\in W_B}(1+e^{-|h(p)|}).
$$

The product is exact because each prime offers the maximizing choice and the other choice with relative weight $e^{-|h(p)|}$. Take logarithms, divide by $H(\log X)$ and use (3). The lower limit is at least $(1-\eta)\int_{-B}^B g(u)\,du$. Letting $B\to\infty$ and $\eta\downarrow0$ proves the theorem.

## Related work and verification

[Weingartner's distribution theorem](https://arxiv.org/abs/1011.4262) studies the limiting density of integers with large $f(n)$ and exhibits the related $\pi^2/6$ correction. Here the threshold grows with the sample size. The disjoint multiples in Section 4 provide a finite-sample lower bound without interchanging the distributional and large-threshold limits. Searches on 10 December 2026 by identifier and by least abundancy witness, including Left to Solve issues and pull requests, found no matching mean formula for A073348. Priority remains unverified.

`python3 verify.py` checks the first 500 least witnesses by direct search, verifies the maximizing integer for $s=8$ by exact rational arithmetic, and checks the lower-bound construction with three switchable primes. These are finite checks of the argument's ingredients.
