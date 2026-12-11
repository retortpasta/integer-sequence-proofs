# Forty questions on integer sequences

[Seven further problems in discrete mathematics](SEVEN.md) · Exact cubic divisor-sum minimum, resistance spectra, dissections, tilings, hypercube paths and lattice searches.

**[Open the 40 standalone repositories](REPOSITORIES.md)** · [日本語の一覧](README.ja.md) · [Expanded A073348 paper](https://github.com/retortpasta/oeis-a073348/blob/main/paper/main.pdf)

Each question now has a public repository with an independent paper, source, verifier and test workflow. The standalone PDFs total 115 pages. This collection retains the original versions of both volumes. On 11 December 2026, [A073348](https://github.com/retortpasta/oeis-a073348) was expanded to include higher moments, rare-event counts and two independent enumerations through one billion. The 40 notes below link to their standalone editions.

**[Expanded Note 18](https://github.com/retortpasta/oeis-a189814)** now gives the growth of right-triangle counts as both sides vary, a closed second constant for squares and exact computations through 100,001 points per side. Its [analytic supplement](https://github.com/retortpasta/oeis-a189814/blob/main/paper/criterion.pdf) relates a discrete error estimate to the Riemann hypothesis. It does not establish RH.

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed research notes

[日本語で読む](README.ja.md) · [Volume I · 24 pages](paper/main.pdf) · [Volume II · 69 pages](paper/volume-2.pdf) · [Search record](SOURCES.md) · [Verification workflow](https://github.com/retortpasta/integer-sequence-proofs/actions/workflows/verify.yml)

These notes investigate specific claims recorded in or linked to the On-Line Encyclopedia of Integer Sequences. Each chapter gives a proposed proof, correction or extension and a Python verifier. A single argument treating several related entries counts once. The collection includes empirical observations and results building on published methods. Priority and peer review remain open.

| Volume | Questions | Scope | Source files |
|---|---|---|---|
| [I](paper/main.pdf) | 01–10 | Two explicit conjectures, one numerical prediction and seven empirical formula problems | [LaTeX](paper/main.tex) |
| [II](paper/volume-2.pdf) | 11–40 | Five predictions and twenty-five empirical formulas or observations | [LaTeX](paper/volume-2.tex) |

## Volume II · Thirty further questions

Three starting points are [a correction to a Fibonacci mean](https://github.com/retortpasta/oeis-a075850), [a sharp threshold for right triangles](https://github.com/retortpasta/oeis-a189814) and [a classification of all attainable tile counts](https://github.com/retortpasta/oeis-a397850). Each note links its primary sources and verification program. Pages below refer to Volume II.

### Arithmetic and growth

| Note | Page | Result |
|---|---:|---|
| [11 · A073348](https://github.com/retortpasta/oeis-a073348) | 3 | For $a(n)=\min\{m:\sigma(m)/m\ge\sigma(n)/n\}$, the logarithm of its mean through $X$ is asymptotic to $(\pi^2/6)\log X/(\log\log X)^2$. The predicted mean grows too slowly. |
| [12 · A075850](https://github.com/retortpasta/oeis-a075850) | 6 | The limiting mean of the largest index $k$ with $F_k$ dividing $n-1$ lies strictly between 4.52653331 and 4.52653332. This refutes the proposed upper bound of 4.5. |
| [13 · A327246](https://github.com/retortpasta/oeis-a327246) | 8 | The decimal length-and-count sequence depends on the seed. A recurrence gives total visits of every length, and 211 is the first repeated output. |
| [14 · A376181](https://github.com/retortpasta/oeis-a376181) | 10 | The exponent for both terms and running maxima is $(\sqrt{3}-1)/2$. The mean and maximum have explicit asymptotic constants. |
| [15 · A397208](https://github.com/retortpasta/oeis-a397208) | 12 | The normalized count converges in every fixed positive integer mean to half the twin-prime constant. This disproves the predicted coefficient 0.39. Pointwise convergence remains open. |

### Boards and tilings

| Note | Page | Result |
|---|---:|---|
| [16 · A187189](https://github.com/retortpasta/oeis-a187189) | 14 | Prove the eight recorded rook-tour polynomials. Give a formula for rectangular boards and the two leading coefficients for any tour length. |
| [17 · A188783](https://github.com/retortpasta/oeis-a188783) | 16 | Prove polynomiality on each parity class of the board size. For eight bishop visits the recorded order 17 reduces to the minimum of 16. |
| [18 · A189814](https://github.com/retortpasta/oeis-a189814) | 18 | On an $(n+1)\times(k+1)$ grid of points, the quadratic is exact precisely for $n\ge k^2$. At $n=k^2-1$ the true count exceeds it by four for $k\ge2$. |
| [19 · A220868](https://github.com/retortpasta/oeis-a220868) | 20 | Reduce the generating functions for all 24 seams. The minimal orders are 6, 7 and 8 for 18, 5 and 1 permutations, respectively. |
| [20 · A397850](https://github.com/retortpasta/oeis-a397850) | 22 | Classify every attainable pair of tile counts on four rows. Exactly one or two Z-pieces are impossible. The existence proof for widths at least eleven was already known. |

### Graph enumeration

| Note | Page | Result |
|---|---:|---|
| [21 · A285880](https://github.com/retortpasta/oeis-a285880) | 24 | For dominating sets on a path of m-cliques, the minimal recurrence order is 2m+1 except at multiples of four, where it drops to 2m−1. |
| [22 · A288030](https://github.com/retortpasta/oeis-a288030) | 27 | Certify the sharp minimal orders for inclusion-minimal grid edge covers at widths 1 through 6, including 18 at width 3 and 378 at width 6. |
| [23 · A290337](https://github.com/retortpasta/oeis-a290337) | 29 | Minimal dominating sets in Möbius ladders have recurrence order 18 and match prism counts by cardinality for every odd length at least three. |
| [24 · A290708](https://github.com/retortpasta/oeis-a290708) | 32 | Crossed prisms have an explicit bivariate series for irredundant sets by size, proving the proposed recurrence and its minimal order eight. |
| [25 · A339117](https://github.com/retortpasta/oeis-a339117) | 34 | Simple cycles in five-row grids have minimal recurrence order 13 and an algebraic growth constant of degree 11. |

### Colourings, patterns and permutations

| Note | Page | Result |
|---|---:|---|
| [26 · A069430](https://github.com/retortpasta/oeis-a069430) | 37 | Count two-colourings of four rows without a top-to-bottom crossing of either colour, up to colour exchange. The minimal order is five. |
| [27 · A209346](https://github.com/retortpasta/oeis-a209346) | 39 | Signed five-bead bracelets of sum zero without a cyclic triple run have least period six and a minimal order-nine recurrence. |
| [28 · A244500](https://github.com/retortpasta/oeis-a244500) | 41 | Prove the maximum-count classification and the $3j^2$ count one below the maximum on side $3j-1$. Side 31 has 1,018,305,794,097,216 maxima. |
| [29 · A252508](https://github.com/retortpasta/oeis-a252508) | 44 | Four-column arrays with complementary diagonal and axial sum restrictions have a minimal order-34 recurrence from index 42 and a cubic growth constant. |
| [30 · A263637](https://github.com/retortpasta/oeis-a263637) | 46 | Permutations moving at most two places with no double ascent have minimal recurrence order five, valid from length ten. |

### Matrices and order constraints

| Note | Page | Result |
|---|---:|---|
| [31 · A185466](https://github.com/retortpasta/oeis-a185466) | 48 | Certify the order-72 recurrence for nine-column arrays with unequal neighbouring determinants. Both parity subsequences have minimal order 36. |
| [32 · A204651](https://github.com/retortpasta/oeis-a204651) | 50 | Prove the fixed-row recurrence with exponent $n+2$ as in the examples, including separate rules for the two exceptional rows. |
| [33 · A224665](https://github.com/retortpasta/oeis-a224665) | 53 | Classify idempotent two-by-two windows in square arrays and prove the ninth-order recurrence for every positive alphabet bound. |
| [34 · A225900](https://github.com/retortpasta/oeis-a225900) | 55 | With at most one increment, the count is eventually polynomial of degree $2^k$ for width $k$. Determine its leading coefficient and prove validity at every positive height through width six. |
| [35 · A266547](https://github.com/retortpasta/oeis-a266547) | 57 | Prove quasipolynomiality for lexicographically sorted binary arrays with decreasing line sums. Width four has minimal order 17 and least period 60. |

### Grid rules and cellular automata

| Note | Page | Result |
|---|---:|---|
| [36 · A202400](https://github.com/retortpasta/oeis-a202400) | 59 | Binary grids avoiding 000 and 010 split into four independent grids. Widths three and four have minimal recurrence orders 14 and 8. |
| [37 · A209539](https://github.com/retortpasta/oeis-a209539) | 62 | The count on an $n\times 4$ strip is $63504\cdot10^{n-6}$ for $n\ge6$. Exchanges across the specified bridges are independent. |
| [38 · A253112](https://github.com/retortpasta/oeis-a253112) | 64 | Knight-distance labelings in three columns have degree eight from n = 11, least quasiperiod four and minimum recurrence order 33. |
| [39 · A267127](https://github.com/retortpasta/oeis-a267127) | 66 | Rule 99 has an explicit cell law. Encoding its rows in any integer base at least two gives a minimal order-11 recurrence. |
| [40 · A271902](https://github.com/retortpasta/oeis-a271902) | 68 | Solve the radial pattern and prove least quasiperiod 12 for the counts. The active fractions tend to 7/24 at even times and 19/24 at odd times. |

## Volume I · The first ten questions

| Note | Source | Result established in the note |
|---|---|---|
| [01 · Pattern-avoiding involutions](https://github.com/retortpasta/oeis-a399659) | [A399659](https://oeis.org/A399659) · numerical prediction | Isolate the two leading poles, correct the coefficient amplitudes and bound the remainder exponentially. |
| [02 · A first-hit time](https://github.com/retortpasta/oeis-a065560) | [A065560](https://oeis.org/A065560) · conjecture | Disprove the little-$o$ estimate. The normalized error has limit inferior $1/2$, with at most $O(X^{2/3})$ exceptions to the first-crossing rule up to $X$. |
| [03 · Partition multiplicities](https://github.com/retortpasta/oeis-a403226) | [A403226](https://oeis.org/A403226) · conjecture | Derive the predicted $n^{-5/4}$ power and the constant $0.30820228959781559\ldots$ in the exponential asymptotic. |
| [04 · Knights on a triangle](https://github.com/retortpasta/oeis-a194492) | [A194492](https://oeis.org/A194492) · empirical | For every $k\ge2$, polynomiality starts at $3k-4$. The polynomial minus the true count one step earlier is $(-2)^{k-1}$. |
| [05 · Sorted binary matrices](https://github.com/retortpasta/oeis-a226870) | [A226870](https://oeis.org/A226870) · empirical | Prove eventual degree $3\cdot2^{k-1}-1$ and the leading coefficient for every width, with exact starts for the five reported widths. |
| [06 · Five-bead necklaces](https://github.com/retortpasta/oeis-a208996) | [A208996](https://oeis.org/A208996) · empirical | Certify the generating function, least quasiperiod 10 and minimal recurrence order 11. |
| [07 · Minimal domination](https://github.com/retortpasta/oeis-a290377) | [A290377](https://oeis.org/A290377) · empirical | Count inclusion-minimal dominating sets of cycle powers and prove minimal order 15 for antiprisms. |
| [08 · Three-row grids](https://github.com/retortpasta/oeis-a288527) | [A288527](https://oeis.org/A288527) · empirical | Count all nonempty undirected simple paths with free endpoints. Prove minimal order nine. |
| [09 · Commuting blocks](https://github.com/retortpasta/oeis-a190033) | [A190033](https://oeis.org/A190033) · empirical | Prove minimal order seven for every column. The last failure is at $n=11$ for $k=1$ and $n=k+8$ otherwise. |
| [10 · Square entries](https://github.com/retortpasta/oeis-a159226) | [A159226](https://oeis.org/A159226) · empirical | Evaluate every square board whose adjacent two-by-two sums equal 26. The proof works by counting pairs of supports. |

## Reproduce

Use Python 3.10 or later. All scripts use the standard library. From the root, run

```sh
python3 -I -B verify_all.py
```

The runner invokes each script in an isolated interpreter with assertions enabled. The notes explain when computation is part of the proof, as in the finite polynomial certificates, and when it is a check on definitions or small cases. In particular, analytic limits in Notes 02, 03, 11, 12, 14 and 15 depend on the written arguments.

To rebuild both manuscripts with XeLaTeX and Latin Modern fonts, run the following commands.

```sh
cd paper
for file in main.tex volume-2.tex; do
    xelatex -halt-on-error "$file" && xelatex -halt-on-error "$file"
done
```

## Research status

OpenAI Codex assisted in finding the targets, developing proofs, programming and writing. These are proposed solutions for review. Neither independent peer review nor priority has been established. No submission to OEIS, a journal or a preprint server is implied.
