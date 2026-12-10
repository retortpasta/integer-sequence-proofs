# Odd Möbius ladders and prisms have the same minimal domination polynomial

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a290337) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Two conclusions

For $n\ge3$ take a ladder with $n$ rungs and close its rails either in parallel, giving the prism $C_n\square K_2$, or exchanged, giving the Möbius ladder on $2n$ vertices. Let $P_n(y)$ and $M_n(y)$ count inclusion-minimal dominating sets in these labeled graphs by cardinality, so a set $S$ contributes $y^{|S|}$.

We prove that **$M_n(y)=P_n(y)$ for every odd $n\ge3$**. We also prove the empirical recurrence and generating function for $a_n=M_n(1)$ in [OEIS A290337](https://oeis.org/A290337). The least eventual order over the rationals is 18. To use the OEIS offset, take $a_1=2$ and $a_2=4$, the counts for the simple graphs $K_2$ and $K_4$.

Set

$$
\begin{aligned}
B(x)&=1+2x^4+x^6,\\
R(x)&=1-x^2-3x^3-4x^4-4x^5-x^6-2x^7\\
&\quad-3x^8-5x^9-4x^{10}-2x^{11}.
\end{aligned}
$$

Then

$$
\sum_{n\ge1}a_nx^n=\frac{xB'(x)}{B(x)}+\frac{2x}{1-x}-\frac{xR'(x)}{R(x)}.
$$

Writing $Q=(1-x)B R$, the recurrence is $\sum_{j=0}^{18}([x^j]Q)a_{n-j}=0$ for $n>18$. The series begins $2x+4x^2+11x^3+28x^4+37x^5+67x^6$.

## Five columns and a twist

A set dominates if every closed neighborhood meets it. It is then minimal if each selected vertex $v$ has a witness $u$ with $N[u]\cap S=\{v\}$. Such a witness certifies that deleting $v$ destroys domination. Conversely without such a witness $v$ could be deleted. Single deletions suffice because domination is monotone.

Use two-bit column masks on an infinite ladder. For five consecutive masks $a,b,c,d,e$, test domination of both vertices of $c$. For each selected vertex of $c$ test for a witness among the six vertices in $b,c,d$, which contain all possible witnesses. Their closed neighborhoods fit into these five columns.

Let $T$ be a matrix with the 256 ordered four-mask windows as states. An allowed transition $(a,b,c,d)\to(b,c,d,e)$ has weight $y^{|e|}$ if the test succeeds and zero otherwise. All other entries vanish. Let $J$ exchange the two rows in every column of a state. Since the test and weights are invariant under that reflection, $J^2=I$ and $JT=TJ$.

On the ordinary prism lift the masks to a sequence of period $n$. On the Möbius ladder lift to a sequence in which advancing $n$ columns exchanges the rows. For $n\ge3$ the projection is bijective on each individual closed neighborhood, so the local test gives the right answer even if several columns within a window represent the same rung. Conversely a path of $n$ transitions ending at its starting window, or its row exchange, gives precisely such a sequence by extending periodically or with the twist. Fixing the starting position fixes the labels. Each independent column of the period is weighted once. Therefore

$$
P_n(y)=\operatorname{tr}(T^n),\qquad M_n(y)=\operatorname{tr}(JT^n).
$$

The two eigenspaces of $J$ are invariant under $T$. Denote the restrictions by $T_+,T_-$ and put $D_\pm(x,y)=\det(I-xT_\pm)$. The two traces above are respectively the sum and the difference of the traces of $T_+^n,T_-^n$.

## Exact determinant identities

A finite calculation detailed below gives

$$
\begin{aligned}
D_-(x,y)&=1+(y-y^2)x^2+2y^3x^4+y^5x^6,\\
D_+(x,1)&=(1-x)^2R(x).
\end{aligned}
$$

For any matrix $U$, the positive powers have trace series $-x\,d\log\det(I-xU)/dx$, by the determinant derivative and the geometric expansion of $(I-xU)^{-1}$. Because $D_-(x,y)$ is even in $x$, every odd power of the minus restriction has trace zero. This proves equality by cardinality at all odd lengths in the stated domain. At $y=1$ the difference of the two trace series gives the proposed generating function. Its first two coefficients are 2 and 4, matching the separate small cases.

The numerator over $Q$ is

$$
x(1-x)(R B'-B R')+2xBR .
$$

The verifier expands both polynomials, compares to the reported coefficients and computes a constant gcd by Euclidean division over the rationals. This certifies order 18 because multiplication by any eventual recurrence polynomial must clear the reduced denominator.

## Reproducing the calculation

Run **python3 verify.py** using Python 3.9 or later. The following details specify why its finite checks suffice.

1. Enumerate the 1024 possible five-column words. Exactly 433 give allowed edges. Group identical polynomial rows, retaining one per class and summing the columns of each class. Three rounds leave 38, 27 and 24 states respectively.
2. To justify this reduction, write the matrix before grouping as $UV$, where $U$ assigns rows to classes and $V$ lists the distinct rows. Equal rows remain equal after applying the exchange to both row indices because the exchange permutes the columns. It thus induces an exchange $J'$ on classes with $JU=UJ'$ and $VJ=J'V$. The quotient $VU$ preserves the ordinary and exchanged traces of every positive power by cyclicity. It therefore preserves the two projected trace series and determinants.
3. For the final quotient $W$, compute $s_k^\pm=(\operatorname{tr}(W^k)\pm\operatorname{tr}(J'W^k))/2$ for $1\le k\le24$. Recover the two determinant coefficient lists by $q_0=1$ and $kq_k=-\sum_{j=1}^k s_j^\pm q_{k-j}$, again by logarithmic differentiation. All later coefficients vanish by dimension. The grouping used polynomial rows, so every entry still has degree at most two in $y$. The eigenspace bases are constant in $y$. Each determinant coefficient therefore has degree at most 48 in $y$. Evaluating at $0,1,\ldots,48$ proves the full minus identity by interpolation. Only the value at one is needed for the plus identity.
4. As an independent check the verifier constructs the finite graphs on the two rails and enumerates all vertex subsets for $3\le n\le7$. It also checks the two exceptional Möbius sizes directly.

## Sources and limits

Eric W. Weisstein introduced [A290337](https://oeis.org/A290337) on 27 July 2017. Andrew Howroyd and Colin Barker supplied the empirical recurrence and generating function on 1 and 2 August 2017. The comparison uses ordinary prisms and concerns inclusion-minimal sets, including those larger than a minimum dominating set.

A search on 10 December 2026 by identifier and terms for minimal domination, Möbius ladders, prism graphs, parity and cardinality, including indexed proof projects and GitHub issues and pull requests, found no earlier proof of these exact identities. This note makes no priority claim.
