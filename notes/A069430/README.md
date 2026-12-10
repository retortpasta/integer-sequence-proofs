# Avoiding crossings in both colours on a four-row strip

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a069430) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## Statement

Fill a four-row, $n$-column rectangle with two colours. Cells sharing a side are adjacent. Forbid a monochromatic path of either colour from the top row to the bottom row. Let $a_n$ be half the number of such colourings for $n\ge1$. Exchanging colours is a fixed-point-free involution. We therefore count only boards whose upper left cell is 0.

We prove the empirical formulas in [OEIS A069430](https://oeis.org/A069430). The reduced generating function is

$$
\sum_{n\ge1}a_n x^n=\frac{7x-45x^2+88x^3-40x^4-8x^5}
{1-19x+98x^2-180x^3+80x^4+16x^5}.
$$

Thus for $n\ge6$ the recurrence is

$$
a_n=19a_{n-1}-98a_{n-2}+180a_{n-3}-80a_{n-4}-16a_{n-5}.
$$

Its order five is minimal even among eventual homogeneous rational constant-coefficient recurrences.

## Proof

Scan columns from left to right. For a valid nonempty prefix retain the colours in the last column and the partition of its four cells into connected monochromatic components **in the entire prefix**. Label each component by its smallest row index in that column. For each component retain two flags recording any contact with the top or bottom row. A component meeting both boundaries would already violate the condition.

To append a column, form eight vertices for the old and new columns. Unite old vertices according to their stored labels. Join each horizontal pair of equal colours and each equal-coloured pair of vertically consecutive new cells. Start with the old boundary flags and mark the new top and bottom vertices. Combine flags by union within the resulting components. Reject if any component meets both boundaries. Keep only new vertices, relabel and repeat. For the first column omit all old vertices and restrict its first colour to zero.

Each future connection to the prefix must go through the last column. A path between its cells in the old prefix can be replaced by an identification of their labels, and any such identification can be expanded back to a path. The same equivalence holds for contacts with either boundary by the flags. Components no longer meeting the new column cannot acquire future edges and can be dropped. These facts prove the transition rule by induction even for paths that reverse their horizontal direction.

Let $u$ count first-column choices by state, $T$ count valid extensions between states with sources indexing rows, and $w$ be the all-ones column. Then $a_n=uT^{n-1}w$. The [verifier](verify.py) expands each reachable state exactly once, testing all 16 new columns per state. There are 44 states and 512 valid transitions counted with multiplicity.

Write $Q(x)=\sum_{i=0}^5q_i x^i$ for the displayed denominator. With zero constant term the coefficients of $Q(x)\sum_{n\ge1}a_nx^n$ through degree 5 are

$$
(0,7,-45,88,-40,-8).
$$

At degree $6+j$ the coefficient equals

$$
u\left(\sum_{i=0}^5q_i T^{5-i}\right)T^j w.
$$

Exact integer calculation gives zero for $0\le j<44$. By Cayley–Hamilton, every later power is a linear combination of those tested, proving the generating function. Finally, the verifier's Euclidean algorithm modulo 3 gives gcd 1. The denominator keeps its degree on reduction, so a common nonconstant primitive integral factor would also retain its degree. Gauss's lemma rules out any common nonconstant rational factor. Every eventual recurrence polynomial must be divisible by the reduced denominator, proving minimality.

## Sources and verification

[R. H. Hardin's A069430](https://oeis.org/A069430), dated 22 March 2002, lists the empirical recurrence by Václav Kotěšovec (28 November 2012) and the empirical generating function by Colin Barker (12 October 2017). A 10 December 2026 check of the identifier, the two-colour crossing restriction and [Left to Solve issues and pull requests](https://github.com/lefttosolve2/open-math-agents/issues?q=A069430) found no earlier proof of the displayed expression. Priority remains unverified. The result concerns four rows and side adjacency only.

Run `python3 verify.py` with assertions enabled. An independent flood fill on all eligible boards through three columns checks the state convention. The finite matrix certificate proves the formula for all lengths.
