# Independent terminal report noise

A fixed schedule may need logarithmically many reports simply to locate a faulty region among many quiet ones when every result can flip. A sequential presence test can spend less on quiet regions, then use a separate parity code to identify the complete syndrome in each occupied region.

## Model and theorem

Retain the [model](model.md) and the original sparse-error promise: an unknown Pauli of weight at most $`t`$ acts before ideal extraction on a possibly reference-entangled code state, with $`L\ge5`$, $`4\le R\le L`$ and $`1\le t\lt L/2`$. After each ideal diameter-bounded stabilizer-product measurement, its one-bit report flips independently with known probability $`0\lt p\lt1/2`$. The input error is fixed independently of private coins and report flips. Repeated measurements, validation rows, the identity stabilizer product with a fresh noisy meter, and every failing branch count. Only the report flips: the data and reference are undamaged by extraction. The output must be the complete original syndrome, with failure probability at most $`\delta`$ for every fixed allowed input, for $`0\lt\delta\le1/3`$.

Put $`B=(L/R)^2`$, $`s=\min(t,R^2)`$ and $`D=s\log_2(1+R^2/s)`$. The optimal hard-cap budgets, with constants depending only on fixed $`p`$, are

```math
\begin{aligned}
m_{\mathrm{fixed}}(p,\delta)
&=\Theta_p\!\left(B[D+\log_2(B/\delta)]\right),\\
m_{\mathrm{ad}}(p,\delta)
&=\Theta_p\!\left(B\log_2((1+t)/\delta)+t\log_2 L\right).
\end{aligned}
```

The fixed schedule may use private randomness but must choose all products before any reports. The adaptive schedule uses private masks and classical feedback. Both counts are hard worst-case caps over every input, coin sequence and report string; exceeding an internal cap is a failed trial, not an uncharged discarded trial.

For fixed $`R,t,\delta,p`$, these orders are $`\Theta(L^2\log L)`$ and $`\Theta(L^2)`$: both [noiseless laws](randomized-readout.md) had order $`\Theta(L^2)`$ there (with the one-fault ideal case in the [exact law](readout-complexity.md)). Thus independent report noise can change the value of adaptivity. The constants are not uniform as $`p`$ tends to zero or one half.

## Random parity rows under noise

Use the two-sector [tiled parity construction](readout-complexity.md#compress-each-tile-independently), with $`T=\Theta(B)`$ tiles and at most $`n=O(R^2)`$ check sites per tile. Across all tiles the syndrome has at most $`4t`$ ones. For a fixed tile vector $`x`$, query a fresh uniform binary mask $`a`$. The report is

```math
Y=a\cdot x+Z\pmod2,\qquad Z\sim\mathrm{Bern}(p).
```

For nonzero $`x`$ exactly half the masks have odd parity, so when the mask is ignored the report is fair. For $`x=0`$ the report is Bernoulli with parameter $`p`$. Independent masks and report noise give independent samples under either hypothesis.

For decoding, keep the masks. Take distinct candidates $`x,y`$ and $`m`$ fresh masks and reports. Conditional on the masks use maximum likelihood (minimum Hamming distance). By Markov's inequality on the square root of the likelihood ratio, the probability of $`y`$ tying or beating the true $`x`$ is at most

```math
b_p^m,\qquad b_p=\tfrac12+\sqrt{p(1-p)}\lt1 .
```

Indeed, if predicted parities agree, the one-row Bhattacharyya coefficient is one; if different it is $`2\sqrt{p(1-p)}`$. Both cases have probability one half over the random mask. Independent row likelihoods multiply. Thus $`\lceil\ln(N/\eta)/(-\ln b_p)\rceil`$ rows suffice for any fixed true vector among at most $`N`$ candidates, with error at most $`\eta`$. A finite ML reference decoder may enumerate candidate supports.

For a nonadaptive schedule use all candidate vectors of weight at most $`\min(4t,n)`$ in each tile. The log cardinality is $`O(D)`$ by sparse counting. Apply the parity-code lemma with $`\eta=\delta/T`$ in each tile and union bound over tiles. This proves the fixed-schedule upper bound.

## Sequential presence tests

For each tile use a fresh sequence of fair masks, ignoring their values in the presence test. The hypotheses are $`H_0:\mathrm{Bern}(p)`$ and $`H_1:\mathrm{Bern}(1/2)`$. Write $`P_j`$ for the one-report law under $`H_j`$. Form the cumulative log-likelihood ratio

```math
S_m=\sum_{j=1}^{m}\ln\frac{P_1(Y_j)}{P_0(Y_j)}.
```

Stop when $`S_m\le-a`$ or $`S_m\ge b`$, with $`a=\ln(32t/\delta)`$ and $`b=\ln(8T/\delta)`$. Only the latter exit selects a tile for decoding. Under $`H_0`$, $`e^{S_m}`$ is a nonnegative martingale; under $`H_1`$ so is $`e^{-S_m}`$. Their maximal inequalities give false-positive probability at most $`e^{-b}`$ and false-negative probability at most $`e^{-a}`$. There are at most $`4t`$ occupied tiles, so the chance of any wrong presence decision is at most $`\delta/4`$.

### A hard aggregate budget

First analyze the uncapped stopping times $`N_i`$. Define $`A_i=a`$ on empty tiles and $`A_i=b`$ on nonempty ones. Sign the increments towards the correct boundary: their mean is a strictly positive KL divergence and their range is bounded, both depending only on $`p`$. If the stopping time exceeds $`m`$, the signed sum is below the correct boundary. For $`m`$ at least twice the boundary divided by that positive mean, Hoeffding's inequality bounds this probability by $`e^{-c_p m}`$. It follows that there are constants $`C_p,c_p>0`$ such that

```math
\Pr\!\left((N_i-\lceil C_p A_i\rceil)_+>u\right)
\le e^{-c_p u}
```

for nonnegative integers $`u`$. (Increasing the constant handles integer rounding.) Hence the exponential moment of the excess at some fixed positive parameter is bounded by a constant depending only on $`p`$. The stopping times across tiles are independent for a fixed input, because masks and report noise are independent. Multiplication of the moment bounds and Chernoff's inequality show that the screen count is at most

```math
C'_p\left[\sum_{i=1}^T A_i+T+\ln(8/\delta)\right]
```

except with probability $`\delta/8`$. With at most $`\min(4t,T)`$ occupied tiles, the bracket is bounded uniformly by a constant times $`B\ln((1+t)/\delta)+t\ln L`$. Impose this uniform bound, with its constant, as the screening cap. Exceeding it is a failed trial.

## Decode every selected tile

The screen finds nonempty tiles, not their syndrome positions or weights. In each selected tile use a single bank of $`r=\lceil C_p\ln(64t/\delta)\rceil`$ fresh validation masks and reports. Given a proposed vector $`y`$ independent of that bank, subtract its predicted parities from the validation reports. If $`y=x`$ the residual bits are Bernoulli with parameter $`p`$; otherwise they are fair. Test their empirical average against the midpoint between $`p`$ and one half. Hoeffding bounds either false decision by $`\eta=\delta/(64t)`$ with suitable $`C_p`$.

Independently generate a stream of fresh fair masks and noisy reports for candidate generation. At radii $`q=1,2,4,\ldots`$ capped at $`n`$, choose an ML candidate of weight at most $`q`$ using the prefix of length

```math
m(q)=\left\lceil C'_p[q\ln(1+n)+\ln(64t/\delta)]\right\rceil.
```

Reuse earlier rows. Break ties by a fixed order and accept the candidate when the stored validation bank accepts it. If none is accepted at the final radius, report failure. For analysis presample the stream independently of the validation bank even though only prefixes are physically queried. Thus every hypothetical candidate at each fixed radius is independent of the bank, regardless of whether that stage is reached. This justifies reuse of the bank without assuming independence conditional on earlier validation results.

For true weight $`k>0`$, the first radius at least $`k`$ is at most $`2k`$ and the number of stages through it at most $`2k`$. At that radius the true vector is among at most $`(1+n)^q`$ candidates, so the [parity-code bound](#random-parity-rows-under-noise) gives failure at most $`\eta`$. Across all nonempty tiles at most $`8t`$ hypothetical validation decisions and $`4t`$ candidate-generation errors matter. Union bound over these events: except with probability at most $`12t\eta\le\delta/4`$, every nonempty tile accepts the correct vector by its first adequate radius. This bound is unconditional for those tiles; there is no conditioning on the screening outcome.

On correct screening and decoding, the cost per tile is $`O_p(k\ln(1+n)+\ln(t/\delta))`$ because prefix rows and the validation bank are reused. Summed over the fixed fault, this is $`O_p(t\ln L+B\ln((1+t)/\delta))`$. Impose a uniform decoding cap of that order, again treating excess as failure. Screen errors, screen cap and decoding errors total less than $`\delta`$. The two caps give the hard adaptive upper bound. Every product is contained in one legal tile, and the correct syndrome determines a valid Pauli frame by the [distance argument](model.md#lattice-input-and-output).

## Confidence converse for arbitrary adaptivity

Use the [packed boxes](readout-complexity.md#packed-box-witnesses). There are $`K=\Theta(B)`$ separated boxes each with $`n_0=\Theta(R^2)`$ matched endpoint-disjoint witness edges. Any query can depend on at most one box's witness subset. Let $`m_i`$ count queries touching box $`i`$ and $`M`$ be the hard cap, so $`\sum_i m_i\le M`$ on every transcript. Include private seeds in the transcript; pad it with noninformative symbols after termination.

Compare zero input to a single representative witness-edge error in box $`i`$. At the same earlier transcript and fixed seed, an adaptive protocol chooses the same next query. Only a query touching that box can differ in its true bit, and its conditional KL divergence is at most

```math
d_p=D_{\mathrm{KL}}(\mathrm{Bern}(p)\Vert\mathrm{Bern}(1-p)).
```

The chain rule bounds full-transcript divergence from zero input to this alternative by $`d_p\mathbb E_0m_i`$. The event “output the zero syndrome” has probability at least $`1-\delta`$ on zero input and at most $`\delta`$ on the alternative. Data processing gives divergence at least $`\operatorname{kl}(1-\delta,\delta)=\Omega(\ln(1/\delta))`$. Summing proves $`M=\Omega_p(B\ln(1/\delta))`$.

## Joint sparsity converse for arbitrary adaptivity

For $`t\le K`$, independently activate one representative edge in each box with probability $`\pi=t/(16K)`$. This prior has at most $`t`$ faults except with probability at most $`1/16`$ by Markov's inequality. Leave it unconditioned and truncate the reader at $`M`$ even on out-of-promise inputs. For fixed private coins, a complete transcript fixes the queried products and outcomes. Its likelihood factors by box because at most one box influences each query and report noise is independent. The chosen query sequence adds no further condition once the transcript is fixed.

Let $`r_p=(1-p)/p>1`$. In a box with $`m_i`$ touching queries the likelihood ratio (active versus zero) is between $`r_p^{-m_i}`$ and $`r_p^{m_i}`$. Both posterior probabilities are at least $`\pi r_p^{-m_i}`$: the smallest possible active posterior is

```math
\frac{\pi r_p^{-m_i}}{1-\pi+\pi r_p^{-m_i}}\ge\pi r_p^{-m_i},
```

and the corresponding zero probability has the same bound since $`1-\pi\ge\pi`$. The posterior is a product; exact whole-syndrome success conditionally on a transcript cannot exceed the product of the largest local posterior masses. At least $`K/2`$ boxes have $`m_i\le2M/K`$. Hence

```math
P_{\mathrm{succ}\mid\mathrm{transcript}}
\le \exp\!\left[-\frac{K\pi}{2}\,r_p^{-2M/K}\right].
```

This holds after averaging over transcripts and coins. The admissible part of the prior instead guarantees unconditional success at least $`(15/16)(1-\delta)\ge5/8`$. Comparison therefore forces $`M=\Omega_p(K\ln(1+t))`$, with the confidence result absorbing bounded $`t`$. The bound uses the full posterior, not just a zero-error transcript.

For the counting bound, the full torus has $`L\lfloor L/2\rfloor`$ endpoint-disjoint horizontal matched edges. Choosing exactly $`t`$ gives distinct full syndromes and log cardinality $`\Omega(t\ln L)`$ since $`t\lt L/2`$. With fixed coins a tree with hard cap $`M`$ has at most $`2^M`$ terminal binary transcripts. Success on the uniform input over the witness set of size $`N`$ is at most $`2^M/N`$, by summing probabilities of correct input-transcript pairs, each at most one and each leaf declaring at most one input. This remains valid with noise and gives $`M=\Omega(t\ln L)`$. When $`t>K`$, it also absorbs $`B\ln(1+t)`$. Together these three lower bounds prove the adaptive order.

## Fixed-schedule converse: noisy localization

The [noiseless randomized fixed-schedule converse](randomized-readout.md#lower-bounds) transfers: an ideal reader can add synthetic independent flips to simulate any noisy fixed schedule. Thus $`M=\Omega(BD)`$.

Choose a uniformly random single-edge witness among the $`Kn_0`$ packed edges, index $`W`$. For seed $`U`$ the reader has a fixed query list; a witness in box $`i`$ can change at most $`m_i(U)`$ queried true bits compared with zero input. Conditional on the seed, the KL divergence from its report transcript law to the zero law is at most $`d_p m_i(U)`$. Average over seeds and witnesses. Using the nonnegative KL divergence between the mixture and the zero law,

```math
I(W;U,Y)\le \frac{1}{Kn_0}\sum_w D_{\mathrm{KL}}
(P(U,Y\mid w)\Vert P_0(U,Y))
\le d_p M/K .
```

All witnesses have different syndromes, so Fano's inequality lower bounds the left side by $`\Omega(\ln(K n_0))`$ for uniform-input success at least two thirds (bounded witness-set sizes are covered by the confidence bound). Since $`Kn_0=\Theta(L^2)`$, this implies $`M=\Omega_p(B\ln L)`$ and in particular $`\Omega_p(B\ln B)`$. With the confidence and ideal bounds this proves the fixed-schedule order.

## Scope, resources and antecedents

Each random mask is a diameter-limited stabilizer product of weight at most $`O(R^2)`$. The [routed meter](circuits.md) uses $`O(R^2)`$ two-qubit gates per row including routing. Every measurement, preparation and reset counts, while serial execution can reuse work registers. Classical likelihood statistics, mask selection, validation storage and ML candidate enumeration have separate costs. The result does not bound optimal total support or adaptive native circuit depth. The adversarial report-flip guarantee in the [exact model](readout-complexity.md#adversarial-flips-of-terminal-reports) and the [data-fault timing obstruction](fault-timing.md) concern different promises.

Classical sequential support recovery already exhibits a log-sparsity versus log-dimension sampling split and uses sequential probability-ratio tests (Malloy and Nowak). Stabilizer-product compression and phenomenological noisy-report correction are also inherited. The task-specific addition is reducing an entire unknown tile syndrome to an exact Bernoulli presence test, paying for the full within-tile decoder and proving the matching converse for every diameter-local parity-query reader under a hard cap. See [source comparison](../references/RELATED_WORK.md#independent-report-noise-and-sequential-screening) and [finite likelihood checks](../verification/README.md).
