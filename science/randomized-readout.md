# Randomized adaptive readout

The [exact deterministic theorem](readout-complexity.md) requires two possible faults to pay the fixed-schedule readout order. Allowing a specified probability of missing the original syndrome changes that law. Under ideal reports and the same diameter cap, private random parity masks screen tiles. A nonzero report then supplies an odd set that can be searched for a defect.

## Model and result

Use the same $`L\times L`$ torus, $`4\le R\le L`$, $`2\le t\lt L/2`$ and full-syndrome output as in the [model](model.md). The Pauli fault is fixed before the extractor's private random choices. For every fixed allowed fault the full reported syndrome must be correct with probability at least $`1-\delta`$, where $`0<\delta\le 1/3`$. The budget is the number of one-bit stabilizer-product measurements on the longest branch over all allowed inputs and all random choices. A measurement has physical support diameter at most $`R`$.

Set $`B=(L/R)^2`$, $`s=\min(t,R^2)`$ and $`D=s\log_2(1+R^2/s)`$. The optimal randomized adaptive budget is

```math
m_{\mathrm{rand}}(\delta)
=\Theta\!\left(B\min\{\log_2(t/\delta),D\}+t\log_2 L\right).
```

The constants are uniform over the stated range. Randomized fixed schedules still require $`\Theta(BD)`$ measurements. In particular, at a fixed fault budget and failure probability, adaptive detection costs $`\Theta(B+\log_2 L)`$. The advantage over a fixed schedule is a factor of order $`\log_2 R`$ when $`B\ge\log_2 L`$ and $`R`$ grows. Demanding sufficiently small failure probability restores the exact fixed-schedule order.

## Screen tiles and decode increasing sparsities

Partition both check lattices into the [same diameter-bounded tiles](readout-complexity.md#compress-each-tile-independently). There are $`T=\Theta(B)`$ tiles in total and at most $`n_{\max}=O(R^2)`$ checks in one tile. A Pauli fault of weight at most $`t`$ creates at most $`4t`$ defects across both sectors after cancellations. Write $`x`$ for the binary syndrome in a tile of $`n`$ checks.

1. **Screen the tile.** Prepare $`r=\lceil\log_2(4t/\delta)\rceil`$ independent fair masks, each including each tile check with probability one half. Measure one stabilizer product per mask and keep the mask and its parity. If all parities are zero, report an empty tile.
2. **Decode at increasing radii.** At radii $`q=1,2,4,\ldots`$, capped at $`n`$, measure the deterministic rows of a parity code that is injective on vectors of weight at most $`q`$. Decode the unique vector of weight at most $`q`$ with these outcomes, if it exists. Compare its predicted parities with the **same** stored screen. Accept the candidate when every parity agrees and otherwise increase the radius. At radius at least the true tile weight, the candidate is the true syndrome and the comparison always passes.
3. **Return the record.** Concatenate the tiles' two sector lists. A correct record gives a valid Pauli frame. Use the same ideal [controlled-Pauli meter](circuits.md) for the screen and the deterministic rows.

The construction of the deterministic rows can use binary coordinates of the first $`2q`$ moments over $`\mathbb F_{2^d}`$, where $`d=\lceil\log_2(n+1)\rceil`$. Pick distinct nonzero labels $`\alpha_i`$ for the checks. For $`0\le j<2q`$, each binary coordinate of

```math
M_j(x)=\sum_{i=1}^{n}\alpha_i^j x_i
```

is a parity query. Two weight-at-most-$`q`$ vectors with the same moments have a difference of weight at most $`2q`$. On its nonzero positions the first as many equations as positions form an invertible Vandermonde matrix, so there is no such nonzero difference. Moment rows can be reused across radii. The identity matrix is a cheaper option when $`2qd>n`$. It is sufficient to enumerate the candidate supports for a reference decoder. The theorem charges the measurements and does not require polynomial classical running time.

For a fixed input, the candidate at each hypothetical radius is determined by the deterministic rows and their answers, independently of the random screen. The screen only determines when to stop revealing that sequence. For a nonzero tile of weight $`k`$, at most $`1+\lceil\log_2 k\rceil\le k`$ wrong candidates can be accepted along it, including the initial zero candidate. The true candidate is accepted by the first radius at least $`k`$. Empty tiles always pass the initial screen. For any fixed wrong candidate $`y`$, each uniform mask gives a fair parity on $`x+y`$. The probability that the screen accepts it is $`2^{-r}`$. A union bound over the at most $`4t`$ potential wrong candidates across the lattice gives an error probability at most $`4t2^{-r}\le\delta`$. Reusing the parities therefore costs $`r`$ per tile, even at high confidence.

On every branch a tile of weight $`k>0`$ reaches at most a radius $`2k`$, and successive radii grow geometrically until the terminal cap. It uses $`O(k\log_2(1+n))`$ rows beyond the screen. Empty tiles spend only the screen budget. The total is $`O(B\log_2(t/\delta)+t\log_2(1+R))`$. When $`\log_2(t/\delta)>D`$, use the exact tiled schedule with $`O(BD)`$ queries. These two schedules prove the desired upper bound.

### A direct odd-mask decoder

At moderate confidence there is also a decoder using only mask parities and binary splitting. Once a mask has odd parity, split its checks into two nearly equal parts. Query one part. It is odd if the bit is one, and the other part is odd if the bit is zero. Continue with the odd part until its sole remaining check is a genuine defect. Subtract the known defect from subsequent parity answers by a classical XOR and start a fresh screen on the residual. The procedure returns a subset of the true syndrome on every branch. At most $`4t`$ screen banks can miss a nonempty residual, as each nonempty bank either discovers a defect or stops its tile. A bank of $`r`$ masks gives the same failure guarantee. The budget is at most $`r(T+4t)+4t\lceil\log_2 n_{\max}\rceil`$. This gives the matching randomized order where $`t\log_2(t/\delta)`$ fits the total budget, including fixed-confidence settings. The increasing-radius decoder handles any confidence in the theorem.

## Lower bounds

Use the [packed boxes](readout-complexity.md#packed-box-witnesses). They supply $`K=\Theta(B)`$ boxes with $`n=\Theta(R^2)`$ pairwise endpoint-disjoint horizontal witness edges in each box. A single query can see at most one box because witness edges in different boxes are separated by more than $`R`$. A subset of witness edges carries a $`Z`$ fault and has a distinct full syndrome. A product query in one box therefore gives one linear bit of that box's subset. For a witness family $`F`$ of size $`N`$, after $`m`$ fixed local rows a uniformly random distinct pair in $`F`$ has equal answers with probability at least

```math
C(m,N)=\max\left\{0,\frac{N/2^m-1}{N-1}\right\}.
```

To see this, let $`N_z`$ be the number of witnesses with word $`z`$. There are at most $`2^m`$ words and $`\sum_z N_z^2\ge N^2/2^m`$. Counting ordered pairs with distinct witnesses gives the bound. The pair difference then produces a zero word, a nonzero syndrome and a fault of weight at most twice the maximum witness weight.

### Confidence costs in every box

Fix the random coins and the whole transcript on the zero fault. Let $`m_i`$ be the number of queries incident to box $`i`$ along this transcript. In each box use the witnesses of weight at most $`\lfloor t/2\rfloor`$. Their number satisfies $`\log_2 N=\Theta(D)`$. For a fixed difference of distinct witnesses, agreement with all the zero-path queries forces the entire adaptive transcript and output to agree with that for the zero fault. Both inputs are allowed, so the collision probability over coins is at most $`2\delta`$ by the two failure guarantees. Averaging over pairs yields $`\mathbb E C(m_i,N)\le2\delta`$.

For $`\delta\le1/16`$, take $`a=\lfloor\min(\log_2 N-1,\log_2(1/(8\delta)))\rfloor`$. When $`m_i\le a`$, the collision bound is at least $`2^{-a-1}\ge4\delta`$, so $`\Pr[m_i\le a]\le1/2`$. For all stated confidences, choosing one representative single-edge fault also gives $`\Pr[m_i\ge1]\ge1-2\delta\ge1/3`$, since zero incident queries always give the zero transcript. Together these bounds give

```math
\mathbb E m_i=\Omega\!\left(\min\{\log_2(1/\delta),D\}\right).
```

Summing over boxes is valid because a query is incident to at most one box. Its result is a lower bound on worst-case depth as well, since every zero-fault path has length at most that depth.

### A joint sparse prior forces the sparsity term

A constant-error reader must return *all* the active boxes correctly. First take $`t\le K`$. Let $`w=\min(n,\lfloor\sqrt t\rfloor)`$ and let $`F`$ comprise all local subsets of weight at most $`w`$. In each box, independently, choose the zero fault with probability $`1-p`$, or the difference of a uniformly random distinct pair from $`F`$ with probability

```math
p=\min\left\{\frac1{16},\frac{t}{32Kw}\right\}.
```

This nonzero fault has weight at most $`2w`$. If $`H`$ is the number of active boxes, $`\mathbb E H=Kp\le K/16`$ and $`\mathbb E(2wH)\le t/16`$. Thus the prior is outside the fault promise with probability at most $`1/16`$. It has more than $`K/2`$ active boxes with probability at most $`1/8`$. The prior is used without conditioning so that its box variables stay independent.

Suppose the worst-case budget is $`M`$. Truncate every branch at $`M`$ queries, which leaves the allowed inputs unaffected. Fix the coins. A transcript determines its queried rows and their reported values. Along a fixed transcript each condition involves just one box, so the posterior law still factors by box, including when the decoder chose future rows adaptively. The probability of correctly reporting the whole syndrome is bounded by the product of the largest local posterior masses.

On a transcript with at least $`K/2`$ boxes reporting only zero values, at least $`K/4`$ of those boxes used at most $`4M/K`$ incident queries. Fix one such box. Its probability of the observed local answers conditional on activity is at least $`C(m_i,N)`$. With $`p\le1/16`$, the zero fault is its posterior mode since its prior mass exceeds the total active prior mass and it always gives those answers. Writing $`c_i`$ for the actual active likelihood of the local answers, its posterior mass is

```math
\frac{1-p}{1-p+pc_i}\le\exp(-pc_i).
```

Indeed the active posterior mass is $`pc_i/(1-p+pc_i)\ge pc_i`$. If $`4M/K\le\log_2 N-1`$, the collision inequality gives $`c_i\ge2^{-4M/K-1}`$. The chance of a transcript with fewer than $`K/2`$ zero-answer boxes is at most $`1/8`$ since only active boxes can give nonzero answers. The unconditional success probability of the reader is consequently at most

```math
\frac18+\exp\!\left(-\frac{Kp}{8}\,2^{-4M/K}\right).
```

These bounds hold for each fixed choice of coins. On the other hand, the promised accuracy and the prior weight bound give unconditional success at least $`(1-\delta)(15/16)\ge5/8`$. This forces $`M=\Omega(K\min\{\log_2 N,\log_2(1+Kp)\})`$ after using the already established $`\Omega(K)`$ bound to cover constant values. Here $`Kp\ge\sqrt t/32`$ when $`t\le K`$, and $`\log_2 N\ge w=\Omega(\min\{n,\log_2 t\})`$. Since $`D=O(n)`$, the resulting bound is $`\Omega(B\min\{\log_2 t,D\})`$.

### Count the possible syndromes and combine

A matching in the entire torus contains $`L\lfloor L/2\rfloor`$ disjoint horizontal edges. Choose a uniform set of exactly $`t`$ of these edges and place a $`Z`$ on each. The syndromes are distinct and the logarithm of their number is $`\Omega(t\log_2 L)`$ for $`t\lt L/2`$. For each fixed choice of coins, a depth-$`M`$ binary tree can succeed on at most $`2^M`$ distinct syndromes. Averaging over coins and over these admissible inputs gives $`M=\Omega(t\log_2 L)`$.

When $`t>K`$, this counting bound already covers the omitted $`B\min\{\log_2 t,D\}`$ term. For all parameter values, combine the three lower bounds and use

```math
\min\{\log_2(t/\delta),D\}
\le \min\{\log_2 t,D\}+\min\{\log_2(1/\delta),D\}.
```

For the fixed-schedule comparison, use a uniform witness of weight at most $`t`$ in box $`i`$ and zero elsewhere. For fixed coins and $`m_i`$ assigned rows, the success fraction is at most $`2^{m_i}/N`$, capped at one. Required average success at least $`2/3`$ implies $`\mathbb E m_i=\Omega(\log_2 N)`$. For example, at most half the witnesses can be decoded on seeds with $`m_i\le\log_2 N-1`$. Summing across disjoint boxes yields $`\Omega(BD)`$, achieved by the exact fixed schedule.

## Physical resources and scope

Every screen or code row selects checks within a tile. Its measured Pauli product has physical support within the diameter cap, and its weight is at most $`4n=O(R^2)`$. A routed controlled-Pauli meter spends one preparation, one binary readout and one reset per queried product plus controlled Pauli gates on its support. Applying the [local direct-product circuit](circuits.md) to a single row uses $`O(R^2)`$ two-qubit gates with bounded-density tile workspace, including routing and uncomputation. These bounds allow a dense screen. The original output-count theorem does not identify an optimal total gate count or adaptive circuit depth. A serial execution can reuse the meter workspace across rows. Choosing the next radius or odd half uses classical feedback, and the screen additionally needs fair random bits and storage for its masks.

All ideal product measurements leave the data and its reference in the same state on every branch because the corrupted encoded input is already an eigenstate. On each successful branch, a weight-at-most-$`t`$ Pauli with the returned syndrome corrects the input while preserving reference correlations. This guarantee concerns faults present before ideal extraction. A wrong record from finite confidence does not supply a guaranteed correction. The [independent terminal report-flip model](noisy-readout.md) gives different hard-cap confidence and localization laws. The [adversarial terminal flips](readout-complexity.md#adversarial-flips-of-terminal-reports) and the [timing obstruction for extraction faults](fault-timing.md) keep their own assumptions.
