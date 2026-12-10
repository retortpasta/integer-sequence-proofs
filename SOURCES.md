# Search record and scope

Search date 10 December 2026, Japan time. This file records what was checked and why each target was retained. Each note links to its primary entry and, where applicable, the results it uses.

## Selection

We compared subjects with the existing research repositories in this account. For example, counting nonattacking pieces on a triangular board differs from counting induced cycles in a knight graph. We searched by sequence number and by the mathematical description, then checked GitHub issues and the [Left to Solve repository](https://github.com/lefttosolve2/open-math-agents) for related submissions. A positive match was checked against the mathematical statement, including the promised domain. Search indexes can lag edits. An empty identifier search cannot rule out earlier work under different terminology, informal solutions or unpublished proofs.

The identifiers refer to distinct questions. Source labels distinguish explicit conjectures, numerical predictions and formulas recorded as empirical. The original contributors retain credit for proposing those formulas. These notes focus on proofs, counterarguments and extensions.

## Volume I

| Source | What the source supplies | What the note adds |
|---|---|---|
| [A399659](https://oeis.org/A399659) | Barnabei, Castronuovo and Silimbani's continued fraction and Guttmann's October 2026 numerical estimates |  [Note 01](notes/A399659/) · Two rigorously isolated poles, amplitudes and an error bound. The [non-D-finiteness proof](https://github.com/lefttosolve2/open-math-agents/pull/221838) is a separate result and is excluded from the count. |
| [A065560](https://oeis.org/A065560/internal) | The little-o expression in the formula field |  [Note 02](notes/A065560/) · Refutation, an exceptional-set bound and a lower limit for the normalized error. The [first crossing](https://oeis.org/A031435) and the 2025 prime inequality counterexample receive separate credit. |
| [A403226](https://oeis.org/A403226) | Jovovic's conjecture of 4 December 2026, including the full constant |  [Note 03](notes/A403226/) · A proof for partitions of twice the index by controlling repetitions of multiplicities and a weighted local probability. [A403228](https://oeis.org/A403228) concerns ordered compositions. |
| [A194492](https://oeis.org/A194492) | The empirical polynomial tail and its proposed starting range |  [Note 04](notes/A194492/) · Proof for all piece counts, signed first error and extension to two-coordinate leapers. [Bogart and Woods](https://arxiv.org/abs/2507.05473) discuss a related square-board method. |
| [A226870](https://oeis.org/A226870) | Empirical degrees and starts for five widths |  [Note 05](notes/A226870/) · General degree and leading coefficient for distinct outputs. No general starting index is claimed beyond those five widths. |
| [A208996](https://oeis.org/A208996) | Hardin's counts and Barker's empirical generating function |  [Note 06](notes/A208996/) · Proof by rational-polytope counting, plus minimal quasiperiod and recurrence order. Reversal is excluded from the equivalence relation. |
| [A290377](https://oeis.org/A290377) | Howroyd's recurrence and Barker's generating function |  [Note 07](notes/A290377/) · A proof via cycle powers and minimality of the recurrence order. The counted sets are minimal under inclusion. |
| [A288527](https://oeis.org/A288527) | Howroyd's sequence and the empirical order-nine recurrence and generating function |  [Note 08](notes/A288527/) · A proof for any length of the three-row grid, with both endpoints arbitrary. |
| [A190033](https://oeis.org/A190033) | An empirical recurrence with explicit thresholds in columns 1 through 8 |  [Note 09](notes/A190033/) · A diagonal transfer proof, the last failure for every width, and minimality of the order. |
| [A159226](https://oeis.org/A159226) | Kotěšovec's empirical formula and generating function from 2012 |  [Note 10](notes/A159226/) · A proof for block sum 26 with any side length at least two, including a finite alphabet method. |

## Volume II

The five predictions are the four analytic estimates in Notes 11, 12, 14 and 15 and the tentative tile-count observation in Note 20. We classify Note 13 as an empirical observation. The other twenty-four targets are empirical enumeration or recurrence claims, sometimes with published special cases. Each linked chapter details its comparisons, related entries and computational evidence.

| Source | Earlier observation or related work | Scope of the argument |
|---|---|---|
| [A073348](https://oeis.org/A073348) | Suggested mean proportional to log X times log log X | [Note 11](notes/A073348/) · For $a(n)=\min\{m:\sigma(m)/m\ge\sigma(n)/n\}$, the logarithm of its mean through $X$ is asymptotic to $(\pi^2/6)\log X/(\log\log X)^2$. The predicted mean grows too slowly. |
| [A075850](https://oeis.org/A075850) | Suggested limiting mean between 4 and 4.5 | [Note 12](notes/A075850/) · The limiting mean of the largest index $k$ with $F_k$ dividing $n-1$ lies strictly between 4.52653331 and 4.52653332. This refutes the proposed upper bound of 4.5. |
| [A327246](https://oeis.org/A327246) | Seed independence and an open-ended question on repetitions | [Note 13](notes/A327246/) · The decimal length-and-count sequence depends on the seed. A recurrence gives total visits of every length, and 211 is the first repeated output. |
| [A376181](https://oeis.org/A376181) | Different numerical exponents for the mean and the maximum | [Note 14](notes/A376181/) · The exponent for both terms and running maxima is $(\sqrt{3}-1)/2$. The mean and maximum have explicit asymptotic constants. |
| [A397208](https://oeis.org/A397208) | Heuristic coefficient 0.39 in a prime representation problem | [Note 15](notes/A397208/) · The normalized count converges in every fixed positive integer mean to half the twin-prime constant. This disproves the predicted coefficient 0.39. Pointwise convergence remains open. |
| [A187189](https://oeis.org/A187189) | Eight polynomials for the square board | [Note 16](notes/A187189/) · Prove the eight recorded rook-tour polynomials. Give a formula for rectangular boards and the two leading coefficients for any tour length. |
| [A188783](https://oeis.org/A188783) | Order 17 for eight visits and a parity formula | [Note 17](notes/A188783/) · Prove polynomiality on each parity class of the board size. For eight bishop visits the recorded order 17 reduces to the minimum of 16. |
| [A189814](https://oeis.org/A189814) | Empirical quadratics and a [2013 question about their coefficients](https://math.stackexchange.com/questions/131880/the-amount-of-right-triangles-on-a-finite-square-rectangular-lattice) | [Note 18](notes/A189814/) · On an $(n+1)\times(k+1)$ grid of points, the quadratic is exact precisely for $n\ge k^2$. At $n=k^2-1$ the true count exceeds it by four for $k\ge2$. |
| [A220868](https://oeis.org/A220868) | One empirical series and a published transfer method with initial values | [Note 19](notes/A220868/) · Reduce the generating functions for all 24 seams. The minimal orders are 6, 7 and 8 for 18, 5 and 1 permutations, respectively. |
| [A397850](https://oeis.org/A397850) | [Tentative observation about one or two Z-pieces](https://math.stackexchange.com/questions/5151663/is-this-a-valid-proof-that-every-4-times-n-rectangle-with-n-ge-11-can-be-til) | [Note 20](notes/A397850/) · Classify every attainable pair of tile counts on four rows. Exactly one or two Z-pieces are impossible. The existence proof for widths at least eleven was already known. |
| [A285880](https://oeis.org/A285880) | Width-three formula and related coupled recurrences in the literature | [Note 21](notes/A285880/) · For dominating sets on a path of m-cliques, the minimal recurrence order is 2m+1 except at multiples of four, where it drops to 2m−1. |
| [A288030](https://oeis.org/A288030) | Width-three series and a general order bound reported sharp through at least width five | [Note 22](notes/A288030/) · Certify the sharp minimal orders for inclusion-minimal grid edge covers at widths 1 through 6, including 18 at width 3 and 378 at width 6. |
| [A290337](https://oeis.org/A290337) | A recurrence and generating function for the total | [Note 23](notes/A290337/) · Minimal dominating sets in Möbius ladders have recurrence order 18 and match prism counts by cardinality for every odd length at least three. |
| [A290708](https://oeis.org/A290708) | Univariate data for irredundant sets | [Note 24](notes/A290708/) · Crossed prisms have an explicit bivariate series for irredundant sets by size, proving the proposed recurrence and its minimal order eight. |
| [A339117](https://oeis.org/A339117) | An empirical series for five rows | [Note 25](notes/A339117/) · Simple cycles in five-row grids have minimal recurrence order 13 and an algebraic growth constant of degree 11. |
| [A069430](https://oeis.org/A069430) | An empirical recurrence counting up to colour exchange | [Note 26](notes/A069430/) · Count two-colourings of four rows without a top-to-bottom crossing of either colour, up to colour exchange. The minimal order is five. |
| [A209346](https://oeis.org/A209346) | A recurrence and generating function for bracelets | [Note 27](notes/A209346/) · Signed five-bead bracelets of sum zero without a cyclic triple run have least period six and a minimal order-nine recurrence. |
| [A244500](https://oeis.org/A244500) | Empirical maximum and near-maximum counts in three size classes | [Note 28](notes/A244500/) · Prove the maximum-count classification and the $3j^2$ count one below the maximum on side $3j-1$. Side 31 has 1,018,305,794,097,216 maxima. |
| [A252508](https://oeis.org/A252508) | An empirical recurrence for restricted window sums | [Note 29](notes/A252508/) · Four-column arrays with complementary diagonal and axial sum restrictions have a minimal order-34 recurrence from index 42 and a cubic growth constant. |
| [A263637](https://oeis.org/A263637) | An empirical recurrence and series for permutations | [Note 30](notes/A263637/) · Permutations moving at most two places with no double ascent have minimal recurrence order five, valid from length ten. |
| [A185466](https://oeis.org/A185466) | A formula with 36 even lags | [Note 31](notes/A185466/) · Certify the order-72 recurrence for nine-column arrays with unequal neighbouring determinants. Both parity subsequences have minimal order 36. |
| [A204651](https://oeis.org/A204651) | An empirical general line with inconsistent indexing | [Note 32](notes/A204651/) · Prove the fixed-row recurrence with exponent $n+2$ as in the examples, including separate rules for the two exceptional rows. |
| [A224665](https://oeis.org/A224665) | A common recurrence for alphabet bounds through seven | [Note 33](notes/A224665/) · Classify idempotent two-by-two windows in square arrays and prove the ninth-order recurrence for every positive alphabet bound. |
| [A225900](https://oeis.org/A225900) | Degree observations for widths through six | [Note 34](notes/A225900/) · With at most one increment, the count is eventually polynomial of degree $2^k$ for width $k$. Determine its leading coefficient and prove validity at every positive height through width six. |
| [A266547](https://oeis.org/A266547) | Recurrences for the first four widths | [Note 35](notes/A266547/) · Prove quasipolynomiality for lexicographically sorted binary arrays with decreasing line sums. Width four has minimal order 17 and least period 60. |
| [A202400](https://oeis.org/A202400) | Empirical recurrences in two related entries | [Note 36](notes/A202400/) · Binary grids avoiding 000 and 010 split into four independent grids. Widths three and four have minimal recurrence orders 14 and 8. |
| [A209539](https://oeis.org/A209539) | A factor of ten after the sixth row | [Note 37](notes/A209539/) · The count on an $n\times 4$ strip is $63504\cdot10^{n-6}$ for $n\ge6$. Exchanges across the specified bridges are independent. |
| [A253112](https://oeis.org/A253112) | Four polynomials by residue class and a recurrence | [Note 38](notes/A253112/) · Knight-distance labelings in three columns have degree eight from n = 11, least quasiperiod four and minimum recurrence order 33. |
| [A267127](https://oeis.org/A267127) | Two series for binary and decimal row encodings | [Note 39](notes/A267127/) · Rule 99 has an explicit cell law. Encoding its rows in any integer base at least two gives a minimal order-11 recurrence. |
| [A271902](https://oeis.org/A271902) | Two series for active counts and partial sums | [Note 40](notes/A271902/) · Solve the radial pattern and prove least quasiperiod 12 for the counts. The active fractions tend to 7/24 at even times and 19/24 at odd times. |

## Examples excluded from the count

- [A082528](https://oeis.org/A082528) has an [earlier stopping-time proof](https://github.com/lefttosolve2/open-math-agents/pull/54165) for all positive real exponents.
- [A121751](https://oeis.org/A121751) already has a [proof submission](https://github.com/lefttosolve2/open-math-agents/pull/24440) and a [shorter version](https://github.com/lefttosolve2/open-math-agents/pull/39141).
- [A394981](https://oeis.org/A394981) has a [range dispute](https://github.com/lefttosolve2/open-math-agents/pull/132697) and a [reference to a proof for the corrected range](https://github.com/lefttosolve2/open-math-agents/pull/18327).
- [A097356](https://oeis.org/A097356) has a [previous treatment of the lower limit](https://github.com/pmaster/math-notes/tree/234ad0364551502b8ca945ba513c4e4d05f28677/notes/partitions-square-root-cutoff). Different meanings of a lower bound complicate attribution.
- [A044043](https://oeis.org/A044043) raised a possible ambiguity about which tilings and neighbours are intended. We excluded it instead of counting a discrepancy under one interpretation.

## What validation means

The accompanying scripts use integer arithmetic, rational calculations, explicit finite enumeration or outward-rounded intervals for their certificates. Prints of decimal approximations are illustrative. For a finite identity used in an infinite argument, the corresponding note states why the tested degree, dimension or span is sufficient. The remaining arguments are mathematical prose. No formal proof assistant certification or independent referee report is claimed.
