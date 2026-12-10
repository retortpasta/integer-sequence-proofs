# The complete tile-count spectrum for four-row tromino and Z-tetromino tilings

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a397850) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

A [Math Stack Exchange post of 12 October 2026](https://math.stackexchange.com/questions/5151663/is-this-a-valid-proof-that-every-4-times-n-rectangle-with-n-ge-11-can-be-til) reports evidence against using exactly one or two Z-tetrominoes in the tilings counted by [OEIS A397850](https://oeis.org/A397850). Here we prove this assertion and classify every possible count. The post already gives a simple extension proof of tileability for all widths at least eleven. We use that extension principle only after resolving each count separately.

## Theorem

Tile a $4\times n$ board with $t$ straight trominoes and $z$ Z-tetrominoes. Allow rotations and reflections of either shape. For integers $n\ge1$ and $z,t\ge0$, a tiling exists exactly when $4n=3t+4z$ and the row below for $z$ allows $t$.

| Z count $z$ | Possible straight tromino counts $t$ |
|---|---|
| $0$ | positive multiples of four |
| $1,2$ | none |
| $3,5$ or even $z\ge6$ | $8,12,16,\ldots$ |
| $4$ or odd $z\ge7$ | $12,16,20,\ldots$ |

For example, at width 16 the possible numbers of Z-pieces are exactly 4, 7 and 10. Among tileable widths the minimum is 0, 4 or 5 according as $n$ is congruent to 0, 1 or 2 modulo 3.

## Why a finite calculation suffices

Area forces $4\mid t$. Appending four straight horizontal trominoes increases $n$ by three and $t$ by four without changing $z$. Thus finding the smallest $t$ at each fixed $z$ suffices. A bounded calculation will give a return with $t\le12$ for every $z\ge3$. A separate unrestricted calculation excludes $z=1,2$.

Start with a semi-infinite strip of height four and an empty mask. A bit at position $4x+y$ records occupancy in column $x$ and row $y$, starting at zero. Keep the three leftmost columns of the remaining strip. The following rules suffice.

1. When the first four bits are set, delete that column by shifting the mask right by four.
2. Otherwise take the first vacant bit of the leftmost column. Place any admissible piece containing it whose bits are disjoint from the occupied ones. Normalize each orientation to minimum coordinates zero and try every vertical translation fitting the strip. The only possible horizontal translation places the leftmost cell in the current column.

Both shapes have horizontal extent at most three. Thus a placement never introduces an unrecorded bit. The two straight orientations and four Z orientations give 16 masks before filtering by the vacant cell and occupied bits. Each tiling yields such a sequence of moves by following the piece covering the chosen cell. Conversely a finite sequence returning to mask zero has filled exactly the deleted columns and nothing beyond them. Its width is determined by area. We allow intermediate returns.

## Reachability certificate

Keep pairs $(b,t)$ of mask and tromino count, dropping a transition if $t$ would exceed 12. Close a set of pairs under all shifts and straight placements by adding unseen successors until none remain. Denote this operation by $C$ and the set of one-Z successors by $Z$. Define

$$
S_0=C(\{(0,0)\}),\qquad S_{j+1}=C(Z(S_j)).
$$

Induction on $j$ shows that $S_j$ contains exactly the reachable pairs after $j$ Z placements with at most 12 straight pieces. No path can decrease its straight-piece count. Each closure visits at most $13\cdot 2^{12}$ pairs, even when the rule generates cycles.

The supplied verifier performs these finite operations. The last column lists all $t$ with $(0,t)\in S_j$.

| $j$ | Number of pairs | Returning counts |
|---:|---:|---|
| 0 | 93 | 0, 4, 8, 12 |
| 1 | 125 | none |
| 2 | 111 | none |
| 3 | 183 | 8, 12 |
| 4 | 232 | 12 |
| 5 | 260 | 8, 12 |
| 6 | 282 | 8, 12 |
| 7 | 257 | 12 |
| 8 | 265 | 8, 12 |
| 9 | 254 | 12 |
| 10 | 265 | 8, 12 |

Crucially the verifier checks **equality of the entire sets** $S_{10}=S_8$. The fixed update map gives $S_{j+2}=S_j$ for every $j\ge8$.

Finally forget the count $t$ entirely and allow unlimited straight placements. The same closure now takes place on at most $2^{12}$ masks. The numbers of masks for $j=0,1,2$ are 35, 45 and 47, with mask zero present only for $j=0$. This excludes one and two Z-pieces at every width. The minimum counts for all other $z$ follow from the table and period, and extension by four straight pieces proves sufficiency. The empty tiling is omitted for positive width.

## Reproduction and prior work

Run `python3 verify.py`. Besides the two closure checks, the script enumerates finite-board exact covers through width 30 by choosing the highest vacant bit. It compares the support with the theorem and the first 18 totals with A397850.

Javier Alejandro Cabrera Otten's [entry of 12 July 2026](https://oeis.org/A397850/internal) records total counts and a recurrence. The [October post](https://math.stackexchange.com/questions/5151663/is-this-a-valid-proof-that-every-4-times-n-rectangle-with-n-ge-11-can-be-til) states the one- and two-piece observation separately from its main question. Searches on 10 December 2026 by sequence identifier and tile-count condition, including GitHub issues and Left to Solve pull requests, found no prior classification. These checks cannot establish priority.
