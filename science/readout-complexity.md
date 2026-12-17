# Diameter and the value of adaptivity

Consider the square toric code on an $`L\times L`$ torus, with data qubits on its edges. Let $`L\ge5`$, $`1\le t\lt L/2`$, and $`4\le R\le L`$ be integers. An unknown Pauli of weight at most $`t`$ acts on a code state before extraction. Each query measures one stabilizer product perfectly, returns one bit, and has data support of diameter at most $`R`$ in the lattice metric. The required output is the full standard syndrome of the input error. The code state may be entangled with a reference.

Write $`B=(L/R)^2`$ and $`s=\min\{t,R^2\}`$. All logarithms in the complexity statements have base two. The minimum number of nonadaptive queries is

```math
m_{\mathrm{nonad}}=\Theta\!\bigl(Bs\log_2(1+R^2/s)\bigr).
```

Here and below the constants are uniform in the parameters. A deterministic adaptive reader may choose the next query and when to stop based on prior outcomes. Its worst-case count satisfies

```math
m_{\mathrm{ad}}=
\begin{cases}
\Theta(B+\log_2 L), & t=1,\\
\Theta\!\bigl(Bs\log_2(1+R^2/s)\bigr), & t\ge2.
\end{cases}
```

The standard syndrome determines a valid Pauli correction. Two errors of weight at most $`t`$ with equal syndrome differ by an element of the Pauli centralizer of weight at most $`2t\lt L`$. The distance $`L`$ forces this element to act as a stabilizer, up to phase. Conversely, distinct syndromes need distinct correction instructions when the protocol reports a Pauli frame for the original data. A common Pauli correction would change both syndromes by the same vector and could not return both to the zero syndrome.

The adaptive count here requires exact deterministic readout. [Randomized readout](randomized-readout.md) gives a separate optimal law at a specified failure probability.

## Packed-box witnesses

Set $`a=\max\{1,\lfloor R/8\rfloor\}`$ and $`q=\max\{1,\lfloor L/(4R)\rfloor\}`$. At each of the $`q^2`$ origins $`(4Ri,4Rj)`$, use the $`a^2`$ horizontal edges connecting $`(2u,v)`$ to $`(2u+1,v)`$ relative to that origin, with $`0\le u,v\lt a`$. The edges inside each box share no vertices. Distinct boxes have pairwise distance greater than $`R`$ between their selected edges, including across the periodic seams. There are $`K=q^2=\Theta(B)`$ boxes, each with $`n=a^2=\Theta(R^2)`$ selected edges.

In one box, place $`Z`$ errors on any subset of up to $`t`$ selected edges. Every subset gives a distinct star syndrome because each edge flips exactly its own two endpoints. For any fixed query list, only queries whose supports intersect that box's selected edges can depend on the subset. These query sets are disjoint across boxes. For each box they must produce distinct strings for all

```math
N_t(n)=\sum_{j=0}^{\min(t,n)}\binom{n}{j}
```

witnesses. The elementary estimate $`\log_2 N_t(n)=\Theta(\min(t,n)\log_2(1+n/\min(t,n)))`$ follows from binomial bounds in the sparse regime and the binomial sum in the dense regime. Each box costs at least $`\log_2 N_t(n)`$ binary outcomes. Summing over disjoint query sets proves the nonadaptive lower bound.

## Compress each tile independently

In each of the two check lattices, divide both cyclic coordinates into balanced intervals with lengths at most $`a`$. The products of these intervals give $`\Theta(B)`$ tiles with $`n=\Theta(R^2)`$ check sites each. The support of all fundamental checks in a tile, including their data edges at the boundary, has diameter at most $`R`$. A Pauli error of weight at most $`t`$ violates at most $`2t`$ checks in each sector, so every tile syndrome has weight at most $`2t`$.

For a tile with $`n`$ checks, take a binary matrix $`A`$ whose kernel contains no nonzero vector of weight at most $`\min(4t,n)`$. Its restriction to weight-at-most-$`2t`$ vectors is injective. A row measures the product of the fundamental checks selected by that row, and its outcome is the corresponding bit of $`A\sigma`$. When $`4t`$ is a fixed fraction of $`n`$ or larger, the identity matrix suffices within the claimed order. Otherwise choose independent fair binary rows. A fixed nonzero difference vector lands in the kernel with probability $`2^{-m}`$ for $`m`$ rows. A union bound over the nonzero differences gives a suitable matrix with $`O(t\log_2(1+n/t))`$ rows.

Choose each matrix once and retain it as part of the schedule. Recover the unique allowed tile syndrome consistent with its measured word, for example by enumerating sparse candidates, then concatenate the tiles in each sector. This proves the nonadaptive upper bound. The [weight-constrained construction](weight.md) gives a different matrix that also limits the number of data qubits touched by each measured product. The guarantees here concern outcome count and exact recovery. A decoder's computation time and the depth of routing to the measured supports are separate resources.

## Adaptive queries with two or more faults

Fix the complete query list on the branch obtained from the identity error. For each packed box, consider the matched-edge witnesses of weight at most $`\lfloor t/2\rfloor`$. Evaluate the fixed list on these witnesses as a mathematical comparison. If two distinct witnesses give the same word, their product has nonzero syndrome and weight at most $`t`$. The product gives the identity outcome on every query of the fixed list. The actual adaptive reader therefore follows the identity branch on this product and gives the wrong syndrome.

Thus the identity branch separates all these witness pairs in each box. Disjointness across boxes and the same binomial count give the nonadaptive lower bound up to constants, since $`\lfloor t/2\rfloor\ge t/3`$ for $`t\ge2`$. The nonadaptive schedule also serves as an adaptive upper bound.

## A single fault can be localized in two stages

Properly color each check lattice with at most five colors, which is possible by its maximum degree four. For each tile and color, measure the product of all that color's checks in the tile. One data fault gives either no defects or two adjacent defects in each sector. The two endpoints have different colors, so every tile-color group contains at most one defect. A negative first-stage product locates the group of one defect, and a positive product certifies an empty group.

At most four groups are active across both sectors. In each active group, measure the products selecting the checks with a one in each bit of their binary location labels. This identifies the unique defect with $`O(\log_2(1+R))`$ queries per active group. The resulting worst-case count is $`O(B+\log_2(1+R))`$.

For the lower bound, the identity branch must contain a query that detects a representative one-edge error in each packed box. This gives $`\Omega(B)`$. A binary decision tree that distinguishes the $`\Theta(L^2)`$ single-edge syndromes also has worst-case depth $`\Omega(\log_2 L)`$. The upper bound is within this order because $`R\le L`$.

## Adversarial flips of terminal reports

Suppose the data error still acts entirely before extraction, and up to $`p\ge0`$ returned bits can be flipped adversarially over the entire procedure. The queries themselves are ideal and do not introduce data faults. With no separate check-weight cap, the minimum nonadaptive count becomes

```math
m_{\mathrm{nonad}}(p)=\Theta\!\bigl(B[s\log_2(1+R^2/s)+p]\bigr).
```

For the lower bound, the words of two distinct witnesses in a packed box must be more than $`2p`$ apart. Otherwise the adversary can make their reported words coincide. Every box therefore pays both the original counting cost and at least $`2p+1`$ queries. For the upper bound, choose independent fair binary rows in each tile. The image of any fixed nonzero difference is uniform and has binomial weight with parameter one half. For $`m\ge8p`$, the chance that its weight is at most $`2p`$ decays exponentially in $`m`$. The same union bound gives the asserted count and separates the report balls of radius $`p`$ for all allowed tile syndromes. The decoder can recover a tile by testing these balls.

For $`t\ge2`$, the same order holds for deterministic adaptive queries. On the reference branch with no data error and no report flips, two packed-box witnesses of weight at most $`\lfloor t/2\rfloor`$ must have words more than $`p`$ apart. Their product could otherwise follow the whole reference branch using at most $`p`$ flips. This gives both the counting cost and at least $`p+1`$ rows per packed box.

For $`t=1`$, the deterministic adaptive count is $`\Theta(B(p+1)+\log_2 L)`$. Repeat each tile-color screening product $`2p+1`$ times to find the active groups. Encode the possible positions of the unique defect in each active group by a binary code of length $`O(\log_2(1+R)+p)`$ and distance at least $`2p+1`$. Such a code exists by the same random-pair distance estimate, and each bit is again queried by selecting the checks whose label has a one in that position. The identity branch must have at least $`p+1`$ detecting queries for a representative one-edge witness in every packed box. The decision-tree lower bound still applies when no flips occur.

The [independent terminal-flip theorem](noisy-readout.md) instead prices a fixed known stochastic flip probability and permits a stated failure probability, counting the longest branch. These guarantees do not follow from a fixed adversarial flip budget.
