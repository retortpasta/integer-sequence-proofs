# Minimal recurrences for binary arrays avoiding 000 and 010

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a202400) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Problem and answer

Write $A(h,w)$ for the number of $h\times w$ binary arrays with neither 000 nor 010 in any three consecutive positions of a row or column. Set $a_w(n)=A(n+2,w)$ for $n\ge1$. The empirical recurrences in [OEIS A202399](https://oeis.org/A202399) and [A202400](https://oeis.org/A202400) for widths 3 and 4 follow from a common factorization. We also show both orders are minimal, even if finitely many initial terms are ignored.

**Theorem.** For $w=3,4$,

$$
\sum_{n\ge1} a_w(n)x^n=\frac{xN_w(x)}{D_w(x)}.
$$

Writing $L(x)=(1-x^2)(1+6x^2+x^4)$, the denominators are

$$
\begin{aligned}
D_3(x)&=L(x)(1+3x^2+x^4)(1-2x-7x^2-2x^3+x^4),\\
D_4(x)&=L(x)(1-6x+x^2).
\end{aligned}
$$

The integer coefficients of $N_w$ in increasing powers, starting at the constant, are

| Width | Coefficients |
|---|---|
| 3 | 126, 189, 1029, 1828, 1733, 2727, −580, −3169, −1651, −1692, −643, 25, −66, 36 |
| 4 | 441, −245, 2401, −269, −2381, 433, −477, 81 |

In particular, writing $D_w(x)=1+\sum_{j=1}^d c_jx^j$, we have $a_w(n)=-\sum_{j=1}^d c_j a_w(n-j)$ for $n>d$, with minimum orders $14$ and $8$ respectively.

## Four independent grids

The forbidden triples are exactly those with both endpoints zero. Thus a zero excludes another zero precisely two steps away horizontally or vertically. Split the cells by the parities of their row and column indices. Within each class, halving distances turns the restrictions into ordinary grid adjacency. Conversely an independent set of zeros in each class specifies a unique admissible array.

Let $I(r,s)$ count independent sets of an $r\times s$ rectangular grid, including the empty set. Put $H_0=\lfloor h/2\rfloor$, $H_1=\lceil h/2\rceil$, and define $W_0,W_1$ similarly from $w$. For every rectangle the decomposition gives

$$
A(h,w)=\prod_{i,j\in\{0,1\}}I(H_i,W_j).
$$

This includes the all-width identity $A(h,2s+1)^2=A(h,2s)A(h,2s+2)$.

For $p_t=I(t,1)$ and $q_t=I(t,2)$ the initial values and recurrences are

$$
p_0=1,\quad p_1=2,\quad p_t=p_{t-1}+p_{t-2},
\qquad
q_0=1,\quad q_1=3,\quad q_t=2q_{t-1}+q_{t-2}
$$

for $t\ge2$. The first follows by inspecting the final vertex. In the ladder, a final empty row contributes $q_{t-1}$. A nonempty final row can be added in two ways to each of the $q_{t-2}$ configurations ending with an empty row and in one way to each remaining configuration on the first $t-1$ rows. This gives the second recurrence.

With $B_3(t)=p_tq_t$ and $B_4(t)=q_t^2$ we obtain

$$
A(2t,w)=B_w(t)^2,\qquad A(2t+1,w)=B_w(t)B_w(t+1).
$$

## Denominators and minimality

Let $\alpha,\beta$ be the roots of $z^2-z-1$ and $u,v$ the roots of $z^2-2z-1$. Their pairwise products satisfy $\alpha\beta=uv=-1$. The two recurrences express $B_w(t)$ as a linear combination of $r^t$ with

$$
R_3=\{\alpha u,\alpha v,\beta u,\beta v\},\qquad
R_4=\{u^2,-1,v^2\}.
$$

Squaring and interlacing as above, a diagonal term contributes a multiple of $r^h$, requiring factor $1-rx$. A cross term for distinct $r,s$ is proportional to $2(rs)^t$ at height $2t$ and $(r+s)(rs)^t$ at height $2t+1$, requiring factor $1-rs x^2$. The distinct products $rs$ are

- Width 3 has $1,-u^2,-v^2,-\alpha^2,-\beta^2$.
- Width 4 has $1,-u^2,-v^2$.

The least common multiple of these factors and all diagonal factors is precisely the stated $D_w$ after expansion. At width 4 the factor $1+x$ from $r=-1$ already divides $1-x^2$. Shifting height to $h=n+2$ preserves the recurrences. Multiplying the first $d$ terms of $\sum_{n\ge1} a_w(n)x^{n-1}$ by $D_w$ and retaining degrees below $d$ gives the two numerator lists. The factors ensure all higher coefficients vanish.

For a short coprimality certificate the following lists represent polynomials $U_w$ in ascending order.

| Width | Coefficients |
|---|---|
| 3 | −5, −8, −6, 4, 8, 3, −4, −2, −6, −7, 1, 2 |
| 4 | 1, 1, 3, −4, 8, −5, 6, 8 |

Direct polynomial division gives $U_wN_w\equiv1\pmod{(17,D_w)}$. Since $D_w$ has leading coefficient $-1$, a nonconstant common factor over the rationals would give a monic common factor over the integers that remains nonconstant modulo 17. As $D_w(0)=1$, the extra $x$ in the numerator cannot cancel either. Every eventual homogeneous constant-coefficient recurrence must have a denominator divisible by the reduced denominator, proving minimality. $\square$

## Independent certificate

Run `python3 verify.py` with Python 3.9 or newer. The script checks the polynomial expansions and modular inverses. Independently it generates every valid row, stores the two previous rows and forbids common zero positions between the new row and the one two rows back. It checks this transfer against direct enumeration for heights up to 4 and against the parity formula through height 110.

This also gives a finite alternative proof of the recurrence. The ordered row-pair state spaces have dimensions $6^2=36$ and $9^2=81$. For a transfer matrix $M$ the residuals after the numerator ends have the form $u^TM^jv$ for fixed vectors. Cayley–Hamilton makes the first $\dim M$ consecutive zero residuals sufficient for all later ones. The script checks 94 and 100 respectively.

## Sources and scope

R. H. Hardin introduced [A202399](https://oeis.org/A202399) and [A202400](https://oeis.org/A202400) in December 2011. Colin Barker's May 2018 generating function in A202400 is recovered above. We treat the two widths as one empirical-formula problem. The general decomposition applies to [A202406](https://oeis.org/A202406) with its height and width offsets.

Searches on 10 December 2026 by sequence IDs, pattern pair and recurrence wording found the empirical statements and no earlier proof of these exact minimal recurrences. A GitHub issue and pull request search by both identifiers included Left to Solve and found no relevant proof. The transfer technique is standard. This note makes no priority claim.
