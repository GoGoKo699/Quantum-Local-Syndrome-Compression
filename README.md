# Quantum Local Syndrome Compression

**How many measurements does a toric-code reader need when faults are sparse and every check is local?** On an $`L\times L`$ torus, a two-stage measurement can save a logarithmic factor when at most one data qubit is faulty. When two faults are possible, exact deterministic adaptivity loses that saving. Randomized screening recovers it at fixed confidence, even when deterministic screening can miss two errors that cancel in a parity report. Independent detector flips introduce a separate logarithmic localization cost that sequential screening can avoid.

The task is to report the full syndrome of an unknown error acting on an encoded state. At most $`t`$ data qubits suffer Pauli faults before extraction, with $`2t\lt L`$. Each direct measurement returns one stabilizer-product parity and has diameter at most $`R`$. Write $`B=(L/R)^2`$ and $`D=s\log_2(1+R^2/s)`$ for $`s=\min(t,R^2)`$.

| Schedule | Optimal worst-case binary readouts |
| --- | --- |
| Fixed, exact or randomized | $`\Theta(BD)`$ |
| Exact adaptive, one possible fault | $`\Theta(B+\log_2 L)`$ |
| Exact adaptive, two or more possible faults | $`\Theta(BD)`$ |
| Randomized adaptive, two or more possible faults | $`\Theta(B\min\{\log_2(t/\delta),D\}+t\log_2 L)`$ |

The table assumes ideal reports. The randomized bound holds for a fixed input fault and a failure probability $`0\lt\delta\le1/3`$ over private coins, counting even the longest query branch. The [randomized proof](science/randomized-readout.md) gives a matching converse for joint recovery of all active tiles.

## Independent terminal report flips

When each ideal product measurement's report independently flips with fixed known $`0\lt p\lt1/2`$, the optimal binary readout count for full original-syndrome recovery at failure probability $`0\lt\delta\le1/3`$ is

| Schedule | Worst-case cap, constants depending on $`p`$ |
| --- | --- |
| Fixed, randomized | $`\Theta_p(B[D+\log_2(B/\delta)])`$ |
| Randomized adaptive | $`\Theta_p(B\log_2((1+t)/\delta)+t\log_2 L)`$ |

At fixed range, fault budget, detector quality and confidence, a fixed reader requires order $`L^2\log L`$ reports but an adaptive reader only order $`L^2`$. The [proof and construction](science/noisy-readout.md) uses sequential likelihood-ratio screening of each tile, independently validated nested parity-code decoding for selected tiles, and a global hard cap charging all failed branches. It matches the converse from local noisy identification, posterior factorization and confidence. Only the reported bit is flipped; no extraction data errors, correlated noise or detector calibration are included. The constants need not remain bounded as $`p`$ approaches either endpoint.

The [exact proof](science/readout-complexity.md) packs separated boxes of independent error locations. Each box needs its own binary outcomes. For two faults, the queries on the no-error branch must already distinguish all single-edge witnesses. A collision lets two errors cancel every measured parity on that branch while leaving a nonzero true syndrome.

The [support tradeoff](science/weight.md) gives the optimum under a per-product Pauli weight cap. With no cap, attaining the fixed-schedule readout order takes aggregate measured weight $`\Theta(L^2\log_2(1+R^2/s))`$. The count and support weight price different operations. The [circuit results](science/circuits.md) also bound final pointer readouts after fixed bounded-depth local processing.

## What detector flips cost under a check-weight cap

With fixed schedules and independent flips, the optimal measurement count and the optimal total number of data touches are attainable together. A constant weight cap now costs order $`L^2\log L`$ reports at fixed confidence. [Proof and example](science/noisy-weight.md)

## Run the extraction

1. **Choose the products.** Partition the star and plaquette lattices into tiles of diameter on the order of $`R`$, including check edges. Choose binary parity rows that separate all tile syndromes with at most $`2t`$ defects. For the adaptive one-fault schedule, screen each tile by check color, then read the coordinates only in flagged groups. For randomized readout, take uniform parity masks in each tile instead. Decode a detected tile at increasing sparsities and compare each candidate with the original masks.
2. **Measure the products.** Prepare a meter in $`|+\rangle`$. Apply the appropriate controlled single-qubit Pauli to each data qubit in a product's support and measure the meter in the $`X`$ basis. Controlled Paulis use CNOT and single-qubit Clifford conjugations. The [native circuits](science/circuits.md) account for the meter's route and give a bounded-density coherent pooling alternative.
3. **Report the syndrome.** Decode the parity bits separately within each tile, then concatenate the star and plaquette results. When the syndrome is correct, any Pauli of weight at most $`t`$ with that syndrome gives a valid correction. The decoder can record it as a Pauli frame or apply single-qubit Paulis. This preserves an arbitrary logical input, including one entangled with a reference.
4. **With independent report noise.** Replace the ideal screening stage with a two-boundary likelihood-ratio test using fresh noisy fair masks. Select only tiles that reach the occupied boundary, then decode those tiles using nested noisy parity codes and an independently collected validation bank; charge every branch to the [hard cap](science/noisy-readout.md#a-hard-aggregate-budget).

A fixed schedule with at most $`b`$ parity rows per tile also has a coherent implementation at depth $`O(R+b)`$ with $`O(L^2)`$ clean ancillary qubits and $`O(L^2b)`$ two-qubit gates. It reversibly pools the elementary syndrome, returns its workspace to zero, and measures only the compressed pointers. This matches the depth-constrained pointer bound when $`b=O(R)`$.

## Read the science

- [Model and output contract](science/model.md)
- [Exact readout, adaptivity and report-flip laws](science/readout-complexity.md)
- [Randomized readout and confidence](science/randomized-readout.md)
- [Independent report noise and the hard-cap adaptive frontier](science/noisy-readout.md)
- [Per-product and aggregate support tradeoffs](science/weight.md)
- [Native circuits, depth and measurement outcomes](science/circuits.md)
- [Fault timing and the reporting target](science/fault-timing.md)
- [Related work and bibliography](references/RELATED_WORK.md)

The ideal randomized law, independent noisy-report law and adversarial noisy-report law have different promises. In the separate exact model, classical bit flips on the reports preserve the adaptive threshold after adding the necessary redundancy. A circuit fault that acts on data can be physically indistinguishable from a fault already present at the input. The exact theorem on report flips assumes the data errors occur before extraction. A circuit that physically corrects a single fault without reporting its original syndrome can do so coherently with zero readouts.

## Learn the project

Daniel Gottesman's *Stabilizer Codes and Quantum Error Correction* (1997) is the educational anchor. The [Gottesman bridge](learning/GOTTESMAN_BRIDGE.md) develops the stabilizer, code-distance and measurement tools used here. The [30-milestone map](learning/MILESTONES.md) follows the model through the proof and resource interpretation. The [reading guide](llms.txt) connects scientific, learning and verification routes.

## Reproduce the finite checks

``` bash
python3 verification/run_all.py
```

The [standard-library verifier](verification/README.md) checks the exact small-lattice extraction, explicit two-error collisions, a compressed block with report corruption, and the randomized tile decoder on every input fault of weight at most two on a small torus. Exact finite likelihood, posterior and sequential-test fixtures check the independent noisy-report analysis.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
