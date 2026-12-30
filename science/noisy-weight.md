# What detector flips cost under a check-weight cap

Use the [toric-code direct measurement model](model.md) with $`L\ge5`$, $`1\le t\lt L/2`$ Pauli errors before extraction, product diameter $`4\le R\le L`$ and Pauli weight at most $`W\ge4`$ after cancellations. A fixed schedule chooses every product in advance. Each reported bit independently flips with fixed known probability $`0\lt p\lt1/2`$. Return the complete original syndrome with failure probability at most $`0\lt\delta\le1/3`$ for every allowed input. All reports count, including repeated or uninformative ones. Private coins are allowed.

Write $`B=(L/R)^2`$, $`s=\min(t,R^2)`$ and $`D=s\ln(1+R^2/s)`$. The optimal hard report cap $`m`$ and optimal sum $`V`$ of measured Pauli weights are

```math
\begin{aligned}
m_*&=\Theta_p\left(B[D+\ln(B/\delta)]+\frac{L^2}W\ln(L/\delta)\right),\\
V_*&=\Theta_p\left(L^2\ln(L/\delta)\right).
\end{aligned}
```

One deterministic list attains both orders. The constants can depend on $`p`$. The total weight counts support touches of direct product meters. Spatial routing, classical decoding and data damage during extraction are separate resources.

## Each location needs evidence

Dropping the weight restriction gives the [unrestricted noisy lower bound](noisy-readout.md) $`\Omega_p(B[D+\ln(B/\delta)])`$. Independently, choose one of the $`2L^2`$ edges uniformly and apply $`Z`$ there. Its two adjacent star defects identify the edge. Let $`P_e`$ and $`P_0`$ be the noisy transcript laws for that edge and for no error, including any random seed. For a fixed list let $`H_e`$ count products anticommuting with that fault. Independence and the fixed schedule give

```math
D_{\rm KL}(P_e\Vert P_0)
=(1-2p)\ln((1-p)/p)\,\mathbb E H_e.
```

Each such product touches the edge, so $`\sum_e H_e\le V`$. The mutual information with the edge is at most the average divergence to $`P_0`$. Fano's inequality requires $`\Omega(\ln L)`$ information. Also, the event of decoding exactly the syndrome of edge $`e`$ has probabilities at least $`1-\delta`$ and at most $`\delta`$ in the two experiments. Binary data processing gives divergence at least $`(1-2\delta)\ln((1-\delta)/\delta)=\Omega(\ln(1/\delta))`$ for each edge. Averaging and combining yields $`\mathbb E V=\Omega_p(L^2\ln(L/\delta))`$ and $`m\ge\mathbb E V/W`$. These bounds allow cancellations within a product.

## Sparse random rows

Tile each check lattice as in the [diameter construction](readout-complexity.md). There are $`T=\Theta(B)`$ tiles with $`n=\Theta(R^2)`$ elementary checks each, up to fixed rounding constants, covering $`2L^2`$ checks in all. Each product inside one tile meets the diameter bound. Each tile syndrome has weight at most $`2t`$. Write

```math
A=\ln(L/\delta),\quad J=D+\ln(T/\delta),\quad
w=\min\left(n,\lfloor W/4\rfloor,\max(1,\lfloor nA/J\rfloor)\right).
```

Independently for each row sample $`w`$ distinct checks uniformly, then include each with probability $`1/2`$ independently. This costs at most $`4w`$ in physical weight. The fair mask avoids a systematic blind spot on even differences. Decode by minimum Hamming distance among allowable tile syndromes. Count a tie as a possible error.

For any fixed nonzero difference of weight $`k\le\min(4t,n)`$ the row detects it with probability

```math
q_k=\tfrac12\left(1-\frac{\binom{n-k}{w}}{\binom n w}\right)
\ge\tfrac12(1-e^{-wk/n}).
```

Use zero for an impossible binomial coefficient. If a fixed matrix maps this difference to a vector of weight $`d`$, an incorrect candidate can tie or beat the true one only if at least half of those $`d`$ positions flip. The exponential moment bound gives probability at most $`\rho^d`$ for $`\rho=2\sqrt{p(1-p)}\lt1`$, including $`d=0`$. Averaging over $`m_0`$ independent rows gives

```math
(1-(1-\rho)q_k)^{m_0}
\le \exp[-c_p m_0\min(wk/n,1)].
```

Take $`m_0=\lceil C_p[J+(n/w)A]\rceil`$ with $`C_p`$ sufficiently large. For $`k\le n/w`$, sum the bound over at most $`n^k`$ differences at each $`k`$. Since $`n\le2L^2`$ and $`T=O(L^2)`$, the geometric sum is at most $`\delta/(2T)`$. For $`k\gt n/w`$ the total number of differences is at most $`\sum_{k\le\min(4t,n)}\binom n k\le e^{O(D)}`$ by the binomial bound, including the dense case. Their sum costs at most another $`\delta/(2T)`$.

For a fixed matrix, the sum over **all differences** of $`\rho^d`$ bounds error simultaneously for every true tile syndrome because the channel adds independent bit flips. Its expectation is at most $`\delta/T`$. Fix a matrix with sum no greater than this expectation in each tile and union bound. This yields a deterministic schedule, with no computational efficiency claim.

## Account for both costs

The choice of $`w`$ gives $`nA/w=O(A+nA/W+J)`$ and $`wJ=O(nA)`$. For the latter, rounding to one is harmless since $`D=O(n)`$ and $`\ln(T/\delta)=O(A)`$. Also $`A=O(J)`$ since $`\ln L=\ln R+\tfrac12\ln B`$ and $`D\ge\ln(1+R^2)`$. Each tile thus uses $`O_p(J+nA/W)`$ reports and total support $`O_p(nA)`$. Summing proves both upper bounds.

For a fixed $`W`$ and confidence the result costs order $`L^2\ln L`$ even at full diameter. With perfect reports the [weight theorem](weight.md) gives order $`L^2`$. At full range with $`t=1`$, a weight of order $`L^2`$ permits order $`\ln L`$ noisy reports. Repeating every row of a dense ideal code independently to high confidence could introduce an avoidable logarithm.

[Anker and Marvian](https://arxiv.org/abs/2509.07288) use classical codes to combine stabilizers. [Guttentag and Gómez-Fonseca](https://arxiv.org/abs/2605.25317) protect reports using sparse generation. The optimization here imposes simultaneous geometric and physical support caps with a worst-case sparse input. Adaptive schedules, correlated meter faults and errors entering during readout require other arguments.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_noisy_weight.py) with `python3 verification/check_noisy_weight.py`. Its final line ends in `OK`. The check exhausts masks on six sites and tests independent bit flips through distance 80. It does not model faults introduced during extraction.

[Learning route](../learning/GOTTESMAN_BRIDGE.md) · [Project overview](../README.md)
