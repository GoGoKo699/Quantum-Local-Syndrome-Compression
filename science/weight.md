# Check weight and total support

The diameter constraint measures how far apart the data qubits in a product can be. Its Pauli weight measures how many data qubits the product actually touches, after cancellations. This page prices both restrictions on the [direct readout model](readout-complexity.md).

## A hard cap on each product

Let every product have Pauli weight at most the integer $`W\ge4`$ in addition to diameter at most $`R`$. Keep $`B=(L/R)^2`$ and $`s=\min\{t,R^2\}`$ and put $`b=\max\{s,R^2/W,1\}`$. With perfect reports the nonadaptive optimum is

```math
m_{\mathrm{nonad}}(W)
=\Theta\!\left(Bb\frac{\log_2(1+R^2/s)}{\log_2(1+b/s)}\right).
```

This is also the optimum for deterministic adaptive queries with $`t\ge2`$. For $`t=1`$, their optimum is

```math
m_{\mathrm{ad}}(W)=\Theta\!\bigl(\max\{B,L^2/W\}+\log_2 L\bigr).
```

If $`W`$ is of order $`R^2/s`$ or larger, the first expression recovers the unconstrained outcome order. At a constant weight cap, its answer is $`\Theta(L^2)`$ even when the diameter is large. The constants in these order bounds are uniform.

### Each supported outcome has limited entropy

Use the [packed boxes](readout-complexity.md#packed-box-witnesses). In a box with $`n`$ matched edges, choose a uniformly random $`k`$-subset, with $`k=\min\{t,\max(1,\lfloor n/2\rfloor)\}`$. If $`n\ge2`$, the full syndrome has entropy $`h_0=\log_2\binom nk`$. If $`n=1`$, instead choose the empty subset and singleton with equal probability, and set $`h_0=1`$. In both cases $`k=\Theta(s)`$ and $`h_0=\Theta(s\log_2(1+R^2/s))`$.

For a query whose actual Pauli support has weight $`w`$, a nontrivial outcome requires at least one selected error edge in that support. Thus its probability is at most $`wk/n`$, using the union bound on the $`k/n`$ inclusion probability of each edge. The outcome entropy is at most $`h_2(\min\{1/2,Wk/n\})`$, where $`h_2`$ is binary entropy. Injectivity requires the joint outcome entropy within the box to be $`h_0`$. By subadditivity the required number of rows is at least

```math
\frac{h_0}{h_2(\min\{1/2,Wk/n\})}
=\Omega\!\left(b\frac{\log_2(1+R^2/s)}{\log_2(1+b/s)}\right).
```

For the last estimate, if $`Wk/n`$ is bounded below by a constant, then $`b=\Theta(s)`$ and the entropy bound reduces to counting. Otherwise use $`h_2(x)=\Theta(x\log_2(1+1/x))`$ for $`0\lt x\le1/2`$, together with $`b=\Theta(R^2/W)`$ in the regime $`Wk/n\ll1`$. All boxes charge disjoint rows. For adaptive $`t\ge2`$, apply the same entropy argument to the fixed identity-branch query list, which is injective on witnesses of weight at most $`\lfloor t/2\rfloor`$. This changes the lower bound by at most a constant factor.

### Balanced parity buckets attain the bound

Use the geometric tiles of the [diameter upper bound](readout-complexity.md#compress-each-tile-independently). It is sufficient to measure fundamental checks one by one when $`t`$ is a fixed fraction of the number $`n`$ of checks in a tile. In that regime $`s=\Theta(n)`$, $`b=\Theta(n)`$, and the displayed formula gives $`\Theta(n)`$ queries per tile.

In the sparse regime, fix a sufficiently large numerical constant $`C`$ and take $`t\lt n/(2C)`$. Set

```math
w=\min\{\lfloor W/4\rfloor,\lfloor n/(Ct)\rfloor\},
\qquad b_0=n/w.
```

In one layer, randomly permute all $`n`$ fundamental checks and partition them into consecutive buckets of at most $`w`$ positions. Measure one product per bucket. Its Pauli weight is at most $`4w\le W`$, and the geometric tile certifies its diameter. There are $`\lceil b_0\rceil`$ buckets, with $`b_0=\Theta(b)`$ uniformly even when $`w=1`$. This is a balanced parity-check layer of the type used in [Gallager's classical code ensemble](https://doi.org/10.1109/TIT.1962.1057683).

Consider a fixed nonzero difference vector with support size $`k\le4t`$. For odd $`k`$, at least one bucket parity is nonzero in every layer. For even $`k`$, all bucket parities can vanish only if the $`k`$ indices can be paired within buckets. There are at most $`k^{k/2}`$ matchings. For a fixed matching, expose its permuted positions one pair at a time. Conditional on all earlier exposures and the first member's position, the partner sits in the same bucket with probability at most $`(w-1)/(n-k+1)\le2w/n`$. Thus the probability the layer misses a fixed even support is at most $`(2k/b_0)^{k/2}`$.

Use $`\ell`$ independent layers. For a fixed allowed $`k`$, a union bound over its possible supports is at most

```math
\binom nk (2k/b_0)^{k\ell/2}
\le \left[\frac{en}{k}(2k/b_0)^{\ell/2}\right]^k.
```

For $`\ell\ge2`$, the factor in brackets is nondecreasing in $`k`$. At $`k=4t`$ it can be made at most $`1/4`$ by taking

```math
\ell=O\!\left(\frac{\log_2(1+n/t)}{\log_2(1+b_0/t)}\right),
```

because $`b_0/t\ge C`$. The sum over $`k`$ is then less than one. Fix a successful list of permutations for each tile size. The resulting rows are injective on weight-at-most-$`2t`$ tile syndromes and give the asserted total count. This argument establishes existence and a finite search for a fixed schedule. Recovery can enumerate the sparse tile syndromes, and the theorem places no time bound on that classical step.

For the adaptive $`t=1`$ upper bound, split each of the properly colored groups in a tile into subgroups of at most $`\lfloor W/4\rfloor`$ checks. Screen each subgroup once and use binary location queries only on the at most four active subgroups. The first stage costs $`O(B+L^2/W)`$ and the second $`O(\log_2(1+R))`$. On the no-error branch every data edge must be touched by a detecting query because a single error can occur there. The cap therefore forces $`\Omega(L^2/W)`$ queries in addition to the existing $`\Omega(B+\log_2 L)`$ lower bound, up to constants.

## Minimum aggregate support at optimal outcome count

For a fixed nonadaptive schedule write $`V=\sum_j w_j`$, where $`w_j`$ is the actual Pauli weight of the product measured in query $`j`$. Repetitions contribute each time. Every schedule with order-optimal outcome count needs the following order of aggregate weight, and one schedule attains both orders simultaneously.

```math
V_{\mathrm{opt}}=\Theta\!\bigl(L^2\log_2(1+R^2/s)\bigr).
```

For the upper bound, use the balanced construction with $`W`$ of order $`\max\{4,R^2/s\}`$. Each of its $`O(\log_2(1+R^2/s))`$ layers uses each fundamental check exactly once. The sum of product weights in one layer is at most four times the number of check sites. The dense regime uses the individual fundamental checks.

For the lower bound, take the witness ensemble used above in every box. Let $`p_j`$ be the probability of a nontrivial outcome when the error is drawn from the unique box whose matched edges meet query $`j`$. Set $`p_j=0`$ for queries that meet no box. The entropy requirement in each box, disjointness, and concavity of $`h_2`$ give

```math
K h_0\le\sum_{j=1}^m h_2(p_j)\le m h_2(\bar p),
\qquad \bar p=\frac1m\sum_{j=1}^m p_j\le\frac{kV}{nm}.
```

If $`m`$ stays within a fixed constant factor of $`Kh_0`$, then $`h_2(\bar p)`$ is bounded below by a positive constant. Hence $`\bar p`$ is bounded away from zero, and $`V=\Omega(nm/k)=\Omega(L^2\log_2(1+R^2/s))`$. The constant in this lower bound may depend on the allowed constant factor in the outcome budget. Measuring the fundamental checks individually uses $`\Theta(L^2)`$ aggregate support and $`\Theta(L^2)`$ outcomes, which can exceed the optimal outcome order in the sparse regime.

An ideal direct meter prepared in $`|+\rangle`$ can apply one controlled single-site Pauli per support qubit and then be read in the $`X`$ basis. The aggregate support counts the controlled data touches of that implementation. Meter transport, pointer storage, classical decoding and any circuit faults have their own costs. The weight theorem gives an optimal support restriction on measured operators in the ideal model. It gives no threshold under faults during the circuit.
