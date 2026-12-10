# Knight-distance labelings on a three-column strip

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a253112) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Result

Start in the upper left square of an $(n+2)\times3$ board, $n\ge1$. If a square has knight distance $d$ from the start, give it an integer label in $[\max(0,d-2),d]$. Along each shortest path from the start the label may rise by zero or one at each step. Unreachable squares receive zero. Write $a(n)$ for the number of labelings. R. H. Hardin's [OEIS A253112](https://oeis.org/A253112), dated 27 December 2014, lists four empirical polynomials and a recurrence.

**Theorem.** The four formulas hold for $n\ge11$. The least eventual quasiperiod is four. The generating series starting at $n=1$ has reduced denominator

$$
D(x)=(1-x)(1-x^4)^8
$$

and numerator of degree 43. Thus the proposed order-33 recurrence holds for $n\ge44$, fails at $43$, and has minimal order even if initial exceptions are allowed.

Here are the four polynomials in Newton form. For $s=11,12,13,14$ and $k\ge0$,

$$
a(s+4k)=\sum_{j=0}^8 c_{sj}\binom{k}{j}.
$$

| $j$ | $s=11$ | $s=12$ | $s=13$ | $s=14$ |
|---|---:|---:|---:|---:|
| 0 | 2327441 | 3609337 | 6243433 | 8189113 |
| 1 | 16554282 | 21682146 | 31470574 | 36588106 |
| 2 | 55404296 | 65335816 | 84658768 | 92033960 |
| 3 | 102418576 | 112867984 | 135461768 | 141700872 |
| 4 | 113729760 | 119959520 | 136374880 | 139521632 |
| 5 | 78705664 | 80733184 | 88137216 | 89034240 |
| 6 | 33728512 | 34015232 | 35952640 | 36067328 |
| 7 | 8323072 | 8323072 | 8552448 | 8552448 |
| 8 | 917504 | 917504 | 917504 | 917504 |

Expanding at $k=(n-s)/4$ gives the recorded monomial forms. Their common leading coefficient is $917504/(4^8\,8!)=1/2880$.

## Distances stabilize

Number rows and columns from zero. On any board with at least five rows, the distance triples for rows zero through two are $(0,3,2),(3,4,1),(2,1,4)$. The row at $i=3+4q+r$, $0\le r<4$, is $2q$ plus the corresponding triple from

$$
(3,2,3),\quad(2,3,2),\quad(3,4,3),\quad(4,3,4).
$$

To certify this, use breadth-first search on the first five rows. For each appended row $i=5,6,7,8$, the claimed distances differ from all their earlier neighbors by one, and every new square has an earlier neighbor of distance one less. The same tests repeat thereafter, since only the preceding two rows are relevant and shifting all three by four adds two throughout. The first test gives a lower bound along any path, while the second supplies realizing paths. This also shows that appending a row never shortens an earlier distance.

## A vector identity proving the polynomial tail

Store the deficit $d$ minus the label at each square. Every edge joins consecutive distance levels, since the knight graph is bipartite, and each such directed edge belongs to a shortest path to its farther endpoint. Therefore the constraint on an edge from smaller to larger distance is exactly that the deficit rise by zero or one. On the boards of heights three and four use their own breadth-first distances, with the isolated center of the three-row board fixed to zero.

Let $V_n$ count valid labelings by their last two deficit triples. Each vector lies in dimension $3^6=729$, including zero entries for unavailable states. For a transition $(u,v)\to(v,w)$ append any triple $w$ with entries between zero and the smaller of two and the corresponding distance. Check each edge to $v$ across a two-column displacement and each edge to $u$ across a one-column displacement. The transition has weight one if all checks pass. There are no edges within a row. Initialize by trying all admissible pairs for rows zero and one. This gives $a(n)=\sum V_n$ because every labeling determines exactly one sequence of triples.

For $n\ge3$ write $V_{n+1}=T_n V_n$. By the distance result, every newly appended row has distances at least two, and $T_{n+4}=T_n$. Define

$$
R_n=\sum_{j=0}^9(-1)^j\binom9j V_{n-4j}.
$$

The [finite certificate](verify.py) computes the following exact values by the transitions above.

| $n$ | Nonzero coordinates of $R_n$ | Sum of coordinates |
|---|---:|---:|
| 47 | 10 | 0 |
| 48 | 8 | 0 |
| 49 | 0 | 0 |

By periodicity, $R_{n+1}=T_nR_n$ for $n\ge49$, since all ten starting indices are at least three. The **whole vector** vanishes at 49 and so at every later index. Its scalar sum therefore vanishes for every $n\ge47$. These are precisely the ninth differences on the four progressions starting at $11,12,13,14$. The first nine counts on each progression determine the polynomial by finite differences and give the table above.

## Minimality

The four progressions have the same eighth difference. Thus $(1-x^4)^8\sum_{n\ge1}a(n)x^n$ has constant coefficients from degree 43 on. Multiplying by $1-x$ gives a polynomial $P$. The same certificate gives

$$
[x^{43}]P=-100,\quad P(1)=917504,\quad P(-1)=-917504,\quad
P\bmod (1+x^2)=-458752x.
$$

No irreducible factor of $D$ cancels. Any eventual linear recurrence must have lag polynomial divisible by this reduced denominator. The primitive fourth-root poles also force any eventual quasiperiod to be a multiple of four, since a degree-eight quasipolynomial with period $m$ has denominator dividing $(1-x^m)^9$. The nonzero coefficient at degree 43 precludes starting the same polynomial tail at ten. This proves the theorem.

## Reproduction and scope

Run `python3 verify.py` with assertions enabled. The exact arithmetic through $n=49$ is part of the proof. The result concerns this width and deficit bound. On 10 December 2026, searches by identifier and knight-distance wording, including GitHub issues and pull requests and the Left to Solve repository, found no earlier proof of these empirical formulas. This limited search does not establish priority.
