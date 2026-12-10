# Simple cycles in five-row grids and an algebraic growth constant

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a339117) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Result

Let $a(n)$ count simple undirected cycles in $P_5\square P_n$, distinguishing different placements and counting each edge set once. The empirical generating function of [OEIS A339117](https://oeis.org/A339117) is correct. Put

$$
\begin{aligned}
N(x)={}&10-42x+149x^2-300x^3-393x^4+693x^5\\
&+230x^6-473x^7-72x^8+202x^9+84x^{10},\\
D(x)={}&1-13x+45x^2-66x^3+17x^4+209x^5\\
&-151x^6-140x^7+112x^8+48x^9-50x^{10}-28x^{11}.
\end{aligned}
$$

Then

$$
\sum_{n\ge2} a(n)x^n=\frac{x^2N(x)}{(1-x)^2D(x)}.
$$

The minimum eventual order of a homogeneous recurrence over the rationals is 13. The limit $\rho=\lim_{n\to\infty}a(n+1)/a(n)$ exists and has minimal polynomial $f(z)=z^{11}D(1/z)$. In particular its algebraic degree is 11. A certified interval is

$$
L<10^{32}\rho<L+1,\qquad L=859721825546174202094788661837449.
$$

## Cycles as two connected regions

Use the planar dual graph. Its vertices are the $4(n-1)$ unit squares and an exterior vertex. Side neighbors are adjacent, and every exposed side gives an edge to the exterior. Parallel edges are retained. Color some squares black and the others white, making the exterior white.

Edges separating colors correspond bijectively to even subgraphs of the original grid. Indeed the incident colors around any grid vertex change an even number of times. The map from face subsets to even edge sets is injective because the dual is connected and the exterior fixes the color choice. It is onto by the cycle-space dimension $|E|-|V|+1=4(n-1)$ over the two-element field. This dimension follows by choosing a spanning tree, assigning all non-tree edge bits freely and using leaf elimination to force the tree edges.

An inclusion-minimal nonempty even edge set is exactly a simple cycle, since any nonempty even subgraph contains a cycle. A nonempty cut is minimal precisely when both color classes are connected. If one class is disconnected a single component defines a smaller nonempty cut. Conversely any cut contained in the given cut must be constant in color on each of the two connected regions and hence is empty or equal to the original cut. Thus we need nonempty connected black squares whose white complement, including the exterior, is connected.

## Sweeping face columns

The occupied columns form a contiguous interval. First count only the occupied interval, requiring a nonempty black subset in every column. Use a persistent exterior vertex called the anchor. In the first column all white squares touch it via the left side. In every column top and bottom white squares touch it as well.

A state records the colors and the partition of the four frontier squares by connectivity in the processed part, including the anchor. Positive labels denote black components, negative labels denote white components, and zero identifies the anchor component. Use the all-zero state just before the first column. For each nonempty mask in the next column, join side neighbors of equal color and add the required anchor links. Reject a transition when an old component disappears without meeting the new frontier or the anchor. Such a white component could never connect to the exterior. A disappearing black component could never meet the nonempty new black column. Relabel the surviving components canonically. The two classes of forbidden disappearances exhaust all irreversible connectivity failures. At the right edge, all remaining white squares meet the exterior directly, so the final test is exactly one black component.

Let $T$ count transitions from row states to column states, $s$ denote the initial index and $v$ the column of final-test indicators. Then $b_j=(T^jv)_s$ counts the possible tight intervals of $j$ face columns. Each end permits an arbitrary number of empty face columns, which preserves both connectivity tests. There is one more vertex column than face columns. Hence the desired generating function is $x\sum_{j\ge0}b_jx^j/(1-x)^2$.

## Certificate for every length

The included program constructs 26 reachable states, 15 accepting states and 198 transitions counted with multiplicity. Set $r_{-1}=0$ and $r_i=Tr_{i-1}+([x^i]D)v$ for $0\le i\le11$. The integer certificate is

$$
\begin{aligned}
((r_i)_s)_{i=0}^{11}={}&(0,10,-42,149,-300,-393,693,\\
&\quad230,-473,-72,202,84),\\
r_{11}={}&84e_s,\qquad Te_s=0,
\end{aligned}
$$

where $e_s$ is the unit column at the start. The last equality holds because every real state has a black square. Therefore

$$
(I-xT)\sum_{i=0}^{11}r_ix^i=D(x)v .
$$

Taking the start component after multiplying by the formal inverse gives $\sum b_jx^j=xN(x)/D(x)$. This proves the claimed identity.

## Growth and minimality

Discard the start and the five states from which acceptance is impossible. The remaining 20-state matrix $M$ has $M^3$ strictly positive, verified by Boolean reachability in exactly three steps. For $j\ge1$, $b_j$ is a nonzero nonnegative initial row times $M^{j-1}$ times a nonzero nonnegative terminal column. Perron–Frobenius gives $b_j\sim c\rho^j$ for some $c>0$ and $\rho$ the positive dominant eigenvalue. For the interval certificate take $w=M^{80}\mathbf1$. The verifier checks

$$
Lw<10^{32}Mw<(L+1)w
$$

coordinatewise. Multiplication by a positive left Perron eigenvector proves the bounds and in particular $\rho>1$. The padding identity gives $a(n)=\sum_{j=1}^{n-1}(n-j)b_j$. Dividing by $\rho^n$, the limit is $c\sum_{t\ge1}t\rho^{-t}>0$, by boundedness of $b_j/\rho^j$ and geometric summability. This proves the ratio limit. Substituting the asymptotic in the eventual recurrence for $b_j$ gives $f(\rho)=0$.

The verifier reduces $f$ modulo 43, checks that it has no root in this field and verifies $z^{43^{11}}\equiv z\pmod f$ there by repeated squaring. Every irreducible factor must then have degree dividing 11, since its roots lie in the field of $43^{11}$ elements. The absence of linear factors and primality of 11 force irreducibility. Since $f$ is monic, it is irreducible over the rationals too. Its reciprocal $D$ cannot divide $N$ of smaller degree. Also $N(1)=88$, so the denominator of the grid series is reduced. Any eventual recurrence polynomial must clear it, proving the least order 13.

## Verification and earlier results

Run **python3 verify.py** with Python 3.9 or later. Alongside the transfer, spectral and irreducibility certificates, the verifier independently traverses cycles from their least labeled vertex through $n=4$, correcting for orientation.

[David Eppstein's 18 March 2011 calculation](https://11011110.github.io/blog/2011/03/18/counting-grid-cycles.html) already uses a square-based transfer and lists the same early counts for four rows of squares. Václav Kotěšovec recorded the empirical series and the numerical limit in [A339117](https://oeis.org/A339117) on 24 November 2020. The method and preliminary counts have precedents. The results certified here are the explicit series, minimal order and algebraic degree of the limit. Searches on 10 December 2026 by sequence number, initial terms, growth digits and grid-cycle terminology, including indexed proof projects and GitHub issues and pull requests, located no previous proof of all these statements. No claim of priority is made.
