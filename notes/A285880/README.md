# An order drop for dominating sets on a path of cliques

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a285880) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Theorem

Let $a_m(n)$ count the dominating sets of $K_m\square P_n$ for $m\ge1$, including $a_m(0)=1$. Consecutive cliques are joined by matching corresponding vertices. The least order of any eventual homogeneous linear recurrence with constant rational coefficients in $n$ is

$$
d_m=\begin{cases}
2m-1 & 4\mid m,\\
2m+1 & 4\nmid m .
\end{cases}
$$

In particular $C_3=K_3$, so the following specialization proves the empirical formulas of [OEIS A285880](https://oeis.org/A285880) after subtracting the constant term.

$$
\sum_{n\ge0}a_3(n)x^n=
\frac{1-x^2-3x^4-x^6}{1-7x-3x^2-5x^3+x^4+3x^5+x^6+x^7}.
$$

## A generating function in terms of Fibonacci powers

Write $F_0=0,F_1=1,F_{j+2}=F_{j+1}+F_j$. Let

$$
u(z)=\sum_{t\ge0}F_{t+1}^m z^t=U(z)/V(z)
$$

in lowest terms with $V(0)=1$. We will show that $A=\sum_{n\ge0}a_m(n)x^n$ satisfies

$$
A=\frac{x^3(1+x^2)U(x^2)}
{(1+x^2)V(x^2)-(1-x^3-x^4+x^5)U(x^2)}.
$$

For a partial choice of the dominating set, let $L_i$ be the generating function for legal continuations when the last clique has $i>0$ selected vertices. Let $G_i$ be the same when the last clique is empty with exactly $i$ vertices already dominated from the left. The variable $x$ counts further cliques. All earlier vertices must already be dominated. Symmetry of the labels makes the counts depend only on $i$. We can start in state $G_m$, so $A=G_m$.

Write $S=\sum_{j=1}^m\binom mj L_j$. A nonempty clique is fully dominated, so

$$
L_i=1+xS+xG_i,\qquad G_m=1+xS+xG_0.
$$

In the second equation another empty clique leaves no vertices dominated there. Put $L_0=A$ as an auxiliary coordinate and $C=A-xG_0$. We now have $L_i=C+xG_i$ even for $i=0$. An empty clique with $i$ covered vertices forces the following clique to include all $m-i$ missing labels unless the sequence can end. With $B_{ij}=\binom{i}{m-j}$ for $0\le i,j\le m$ and impossible binomials interpreted as zero, this gives

$$
G_i=x(BL)_i+[i=m]H,\qquad H=1+xG_0-xA.
$$

The correction replaces the fictitious $xL_0$ term in row $m$ by the options of stopping or appending an empty clique. In particular $G_0=xL_m=x(C+xA)$, which yields

$$
C=\frac{1-x^3}{1+x^2}A,\qquad H=1+(1-x)A-C .
$$

Let $R=(I-x^2B)^{-1}$, let $\mathbf1$ denote the vector of ones and $e_i$ a coordinate vector. The equations say $L=R(C\mathbf1+xHe_m)$. Since $Be_m=\mathbf1$ and $m\ge1$, we have $e_0^TRe_m=x^2e_0^TR\mathbf1$.

The quantity $e_0^TB^t\mathbf1$ counts strings of $t$ subsets of $m$ labels after a fixed empty subset, with consecutive subsets having full union. For each label independently its first bit must be one and consecutive zeros are forbidden. There are $F_{t+1}$ possibilities, including one for $t=0$. Consequently $e_0^TR\mathbf1=u(x^2)$. Taking coordinate zero gives $A=u(x^2)(C+x^3H)$, proving the displayed quotient. For $m=3$ we have $U=1-2z-z^2$ and $V=1-3z-6z^2+3z^3+z^4$.

## Which factors cancel?

Set $\phi=(1+\sqrt5)/2$ and $\lambda_j=(-1)^j\phi^{m-2j}$. Binet's formula gives

$$
u(z)=5^{-m/2}\sum_{j=0}^m(-1)^j\binom mj\frac{\lambda_j}{1-\lambda_j z}.
$$

The poles are distinct with nonzero residues. Thus $V=\prod_{j=0}^m(1-\lambda_jz)$ has degree $m+1$. The coefficient of $1/z$ in this expansion at infinity vanishes by the alternating binomial sum, so $\deg U\le m-1$. Both polynomials are rational since conjugation permutes the factors and the series is rational over the rationals.

In the quotient for $A$, the denominator has degree $2m+4$ because the term with $U$ has degree at most $2m+3$. It vanishes to order exactly three at zero since $A(0)=U(0)=1$. Removing $x^3$ leaves degree $2m+1$. Away from $x^2=-1$ there is no further cancellation, by coprimality of $U,V$. At $x^2=-1$ the coefficient $1-x^3-x^4+x^5$ is $2x\ne0$. Hence cancellation occurs precisely if $U(-1)=0$.

At such a zero $V(-1)\ne0$. If its multiplicity in $U$ exceeds one, the denominator has a simple zero at each of $x=\pm i$. For a simple zero in $U$, division of the denominator by $1+x^2$ gives there $V(-1)-2xU'(-1)$, which is nonzero by its real part. Thus the only possible drop is exactly two.

## The value at minus one

If $m\equiv2\pmod4$, the central $\lambda_{m/2}$ equals $-1$. Thus $V(-1)=0$ and $U(-1)\ne0$. If $4\mid m$, there is no pole. Pair indices $j,m-j$ in the sum for $u(-1)$. Their $\lambda$ values are reciprocals with the same signed binomial weights. Since $y/(1+y)+(1/y)/(1+1/y)=1$, each pair contributes half its total signed weight, and the central value $y=1$ does likewise. The alternating sum vanishes.

Finally let $m$ be odd. The paired values are $y,-1/y$ and the signs are opposite. Apart from the constant factor $5^{-m/2}$ the sum is

$$
\sum_{j=0}^{(m-1)/2}(-1)^j\binom mj
\frac{\phi^{2(m-2j)}+1}{\phi^{2(m-2j)}-1}.
$$

The absolute summands increase strictly, since the binomial coefficients increase up to the center and the positive fractions increase as their exponents decrease. Pairing from the last term backwards shows the sum has the sign of its last term. It cannot vanish. This proves the claimed dichotomy.

The reduced denominator of a rational generating series determines its minimum eventual order. Multiplication by any recurrence polynomial must yield a polynomial, forcing divisibility by that denominator. Conversely the denominator itself yields such a recurrence.

## Checks and related work

Run **python3 verify.py**. The verifier pairs the conjugate factors using Lucas numbers, computes polynomial gcds over the rationals for $1\le m\le12$, and compares the resulting counts against independent subset transfers for $m\le6$ through length 40 and exhaustive small grids.

Andrew Howroyd recorded the width-three formulas in [A285880](https://oeis.org/A285880) on 15 May 2017. Related work includes [Kotek, Preen and Tittmann, Section 4](https://combinatorialpress.com/article/jcmcc/Volume%20101/vol-101-paper%2019.pdf), which already gives coupled recurrences for domination polynomials of the same graph family, and [Mertens, 2024](https://arxiv.org/abs/2408.08053) on grid and cylinder domination. The distinction here is the reduced scalar recurrence order for counts at weight one. Searches on 10 December 2026 by identifier, graph family, Fibonacci powers and minimal order, including GitHub issues and pull requests and indexed proof projects, located no earlier proof of the order dichotomy. No priority claim is made.
