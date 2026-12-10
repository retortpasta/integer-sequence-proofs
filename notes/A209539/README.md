# A factor of ten for right-handed knight permutations

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · Unrefereed

[Standalone edition](https://github.com/retortpasta/oeis-a209539) · [Collection](../../README.md) · [Verification program](verify.py) · [PDF](../../paper/volume-2.pdf)

## The question

R. H. Hardin's [OEIS A209539](https://oeis.org/A209539), dated 10 March 2012, counts permutations of an $n\times4$ board in which every cell stays put or moves two squares forward and one to its right, with the forward direction chosen among the four compass directions. With rows increasing downward, the nonzero displacements are

$$
(-2,1),\quad(1,2),\quad(2,-1),\quad(-1,-2).
$$

Let $a(n)$ be the count. The empirical relation $a(n)=10a(n-1)$ for $n>6$ follows from a decomposition into four-cycles. In fact

$$
a(1),\ldots,a(5)=1,4,72,729,6480,\qquad
a(n)=63504\cdot10^{n-6}\quad(n\ge6).
$$

There is a probabilistic refinement. In a uniformly random admissible permutation, the exchanges on the bridges specified below are mutually independent.

## The graph on the strip

Connect cells when the difference is one of the four allowed moves. Both directions of each edge are legal. A permutation is a disjoint collection of fixed points, edge exchanges and oriented cycles of length at least three, covering the board.

On the infinite four-column strip divide the cells into blocks indexed by $a\in\mathbb Z$. In increasing row order block $a$ is

$$
(a,1),\quad(a+1,3),\quad(a+2,0),\quad(a+3,2).
$$

These blocks partition the strip since each column has its own row offset. Within a block each of the first and last cells is adjacent to both middle cells and there are no further edges, giving a four-cycle. Direct substitution of the displacements gives exactly one further edge from the last cell of block $a$ to the first cell of block $a+5$, and the reverse edge from the first cell to the preceding block. These edges are bridges since each residue class of block indices modulo five forms a chain.

Restrict to rows $0,\dots,n-1$. For $n\ge6$ the surviving blocks are indexed by $-3$ through $n-1$. There are $n-3$ full blocks and one block of each size $1,2,3$ at each end. The bridges still present are indexed by

$$
-3\le a\le n-6,
$$

where a bridge index denotes the earlier block.

## Independence at the opposite vertices

A permutation using a bridge must use it in both directions. Otherwise its cycle of length at least three would provide another path between the two ends. Every subset of bridges is possible because all their endpoints are distinct. Fix a subset and remove the exchanged endpoints. The remaining count factors over blocks.

In a full block there are nine permutations. These are the identity, four single exchanges, two double exchanges and the two orientations of the four-cycle. With either of its two bridge endpoints removed, there are three choices on the remaining path of three vertices. With both removed, only the identity remains. Consequently each endpoint removed multiplies the count by $1/3$, even if the other endpoint is removed too.

For a partial block just one bridge endpoint is present. The table also gives the ratio $\rho$ of the count after removal to the original count.

| Block size | Original | After one removal | $\rho$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | $1$ |
| 2 | 2 | 1 | $1/2$ |
| 3 | 3 | 1 | $1/3$ |
| 4 | 9 | 3 | $1/3$ |

The size-three block has the bridge endpoint in the center of its three-vertex path. This explains why sizes three and four have the same ratio.

Give each used bridge $a$ a formal weight $z_a$ and let $\rho_a$ denote the ratio for block $a$. Summing the factored counts over bridge subsets gives the multivariate enumerator

$$
36\cdot9^{n-3}\prod_{a=-3}^{n-6}(1+z_a\rho_a\rho_{a+5}).
$$

After normalizing at all $z_a=1$, this is a product of Bernoulli generating functions, proving independence.

## The recurrence

The two singleton blocks contribute two bridge factors $1+1/3$ and the two size-two blocks contribute $1+1/6$ twice. These four bridges are distinct even at $n=6$ since the two short blocks at either end are separated from those at the opposite end by at least six block indices. All $n-6$ remaining factors are $1+1/9$. Hence

$$
a(n)=36\cdot9^{n-3}(4/3)^2(7/6)^2(10/9)^{n-6}
=63504\cdot10^{n-6}.
$$

The initial values follow by assigning the destinations of the cells successively. Start with count one at the empty mask of used destinations. For each source, add the count at each mask to the masks formed by adding one unused legal destination. After all sources, the count at the full mask is the permanent and gives the values above. In particular $63504\ne10\cdot6480$, so the proposed starting point is sharp.

## Reproduction and scope

Run `python3 verify.py` with assertions enabled. It checks the block edges and local permutations, computes the independent permanent for heights one through twelve and tests two successive prescribed bridge exchanges.

The target is column four of [A209543](https://oeis.org/A209543). A search on 10 December 2026 by identifier and right-handed knight terminology, including GitHub issues and pull requests and the Left to Solve repository, found no prior proof of the formula. Priority remains unverified. The four-column width is used explicitly in the block partition.
