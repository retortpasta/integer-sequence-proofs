# Rule 99 in every integer base

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a267127) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Problem and cell law

The elementary cellular automaton Rule 99 starts here from a single one at the origin on an otherwise zero line. On three consecutive bits $a,c,d$, the new center is bit $4a+2c+d$ of 99, numbered from the right starting at zero. Denote the bit at site $i$ after $n$ steps by $v(n,i)$.

Read the row on the interval $[-n,n]$ as an integer in base $b\ge2$,

$$
u_b(n)=\sum_{i=-n}^n v(n,i)b^{n-i}.
$$

[OEIS A267127](https://oeis.org/A267127) uses $b=10$ to display the binary digits, while [A267128](https://oeis.org/A267128) uses $b=2$. We prove the two empirical generating functions simultaneously and show that the least eventual recurrence order is eleven in every integer base $b\ge2$.

**Cell formula.** Put $m=\lceil n/2\rceil$ and use brackets for indicators. Then

$$
v(n,i)=
\begin{cases}
n\bmod2 & |i|>m,\\
[i-n\not\equiv2\pmod3]&-m\le i<0,\\
[i+n\equiv0\pmod3]&0\le i\le m.
\end{cases}
$$

Thus two different period-three words expand into a background that flips at every step.

**Proof.** The proposed formula starts with exactly the initial configuration. Check the update for $0\le n<16$ at sites $-n-1$ through $n+1$ using the three cases above. This finite check is included in [verify.py](verify.py). Farther out the background flips because the outputs on $000$ and $111$ are one and zero.

For $n\ge16$ every check reduces to one six steps earlier. For $|i|\le4$ keep the site fixed. The center and its neighbors are inside the inner interval at both times since $\lceil(n-6)/2\rceil\ge5$, and the three-periodic tests agree. For $|i|\ge5$ translate the site and its neighbors three units toward zero. All keep their signs and their membership in the inner interval, because the two radii at times $n$ and $n+1$ both decrease by three when six is subtracted from time. All congruences are unchanged. This proves all local updates, so the asserted formula is the unique evolution.

## The generating function

Put

$$
D_b(x)=(1-x^2)(1-b^4x^2)(1-bx^2)(1-b^3x^2)(1-b^3x^3)
$$

and

$$
\begin{aligned}
N_b(x)={}&1+b^2x-(1+b^4)x^2+(1-b^3-b^2)x^3-b^4x^5\\
&+(-b^9+b^8+b^4-b^3)x^6+b^7x^7\\
&+(b^{10}+b^9-b^8+b^7+b^6)x^8-2b^{10}x^{10}.
\end{aligned}
$$

**Theorem.** The row series is $\sum_{n\ge0}u_b(n)x^n=N_b(x)/D_b(x)$ in lowest terms.

To see why finitely many terms suffice, fix $n=6k+r$ for $0\le r<6$. Split the word from left to right into the two background intervals and two inner intervals, in their actual order. Their lengths are $n-m,m,m+1,n-m$, each of the form $3k+c$. In each interval the periodic word begins in a phase independent of $k$, since its initial index changes by a multiple of three. Each block therefore consists of $k$ copies of a fixed triple followed by a fixed suffix. A triple of base-$b$ value $T$ repeated $k$ times contributes $T(b^{3k}-1)/(b^3-1)$ before the suffix is appended. Concatenation shifts each preceding value by a power $b^{3k+c}$. Thus $u_b(6k+r)$ is a polynomial in $b^{3k}$ of degree at most four.

By summing geometric series, the row series has a denominator

$$
E_b(x)=\prod_{\ell=0}^4(1-b^{3\ell}x^6)
$$

with numerator of degree below 30. The five displayed factors of $D_b$ divide respectively the factors at $\ell=0,4,1,3,2$ of $E_b$. As $\deg N_b<\deg D_b$, the same degree bound holds on writing $N_b/D_b$ over $E_b$. The coefficient identity up to $x^{29}$ therefore suffices.

The certificate computes the first 30 terms from the cell formula, multiplies by $D_b$ and checks equality with $N_b$ modulo $x^{30}$. Each tested coefficient has degree at most $58+11=69$ in $b$, so the 70 evaluations at integers zero through 69 are an exact polynomial identity check. Here the small values zero and one are only interpolation nodes.

## No cancellation

Let $Q(y)=y^{10}N_b(1/y)$. For the five pairs

$$
(d,a)=(2,0),(2,4),(2,1),(2,3),(3,3)
$$

take the product of $Q(y)$ over the roots of $y^d=b^a$, with multiplicities. Multiplying all five results gives

$$
b^{72}(b-1)^{25}(b+1)^{12}(b^2+1)^4
(b^2-b+1)^4(b^2+b+1)^{12}.
$$

For a direct check set $s=b^a$ and reduce $Q$ modulo $y^d-s$. A remainder $e+fy$ for $d=2$ gives product $e^2-sf^2$. A remainder $e+fy+gy^2$ for $d=3$ gives $e^3+sf^3+s^2g^3-3sefg$. These identities follow by multiplying at the two or three roots. Each remainder coefficient has degree at most $10+4\cdot5=30$ in $b$. Hence the combined product has degree at most $5(3\cdot30+8)=490$. The included certificate verifies the displayed factorization by 491 exact integer evaluations.

The product is positive for every integer $b\ge2$. Thus no reciprocal root of $D_b$ vanishes in $Q$, and there is no cancellation. Every eventual homogeneous linear recurrence with constant coefficients would multiply the row series by its lag polynomial to give a polynomial. The reduced denominator must divide that lag polynomial, proving the minimum order eleven.

## Sources and reproduction

Robert Price's January 2016 Rule 99 entries above give the empirical formulas credited to Colin Barker on 11 January 2016 and 19 April 2019. Searches by identifiers and single-cell Rule 99 terminology on 10 December 2026, including GitHub issues and pull requests and the Left to Solve repository, found no earlier proof of these exact formulas. This search does not establish priority. The seed and observation window are fixed as specified above.

Run `python3 verify.py` with assertions enabled to reproduce both finite polynomial certificates and a direct comparison of the cell formula with evolution through time 100.
