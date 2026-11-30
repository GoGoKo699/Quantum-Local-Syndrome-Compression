# Related work

## Stabilizer compression and adaptivity

Anker and Marvian build syndrome measurement schedules by combining elementary stabilizers using classical codes. They apply this construction to subsets of generators, including the surface code, and discuss trading product weight for the number of measurements. This project's tiled parity measurements inherit that mechanism. Its new statements use a hard geometric diameter and an adversarial sparse input-error promise. Under those promises the packed-box converse gives the optimum, and the no-error branch fixes the worst-case value of deterministic adaptivity. [Compressing Syndrome Measurement Sequences, §§ III and VI](https://arxiv.org/html/2509.07288v1).

Berthusen, Tan, Huang and Gottesman use detection outcomes to decide which measurements to perform next. Their example concatenates an error-detecting code with a hypergraph product code and studies circuit performance. The two-stage detector in this project inherits the detection-first strategy. The adaptive advantage here concerns worst-case exact reporting on the toric code, with a sharp distinction between one possible fault and two in the exact deterministic model. The [randomized law](../science/randomized-readout.md) quantifies how a permitted failure probability changes the count. [Adaptive Syndrome Extraction](https://doi.org/10.1103/ps3r-wf84).

Delfosse, Reichardt and Svore construct short weakly fault-tolerant schedules under an abstract fault model. Their residual-error guarantee remains meaningful when errors enter during extraction. The input-syndrome guarantee here has a different timing target. [Beyond Single-Shot Fault-Tolerant Quantum Error Correction](https://arxiv.org/abs/2002.05180).

## Local circuits and readout errors

Delfosse, Beverland and Tremblay lower-bound local stabilizer-measurement circuit depth using correlations across cuts. Chu formulates an intrinsic cut cost for exact syndrome extraction and proves corresponding hardware-dependent depth bounds. Those costs concern extracting the specified stabilizer information across an unrestricted data input. The pointer converse here counts measured binary output bits when the input is already promised to be a toric-code state with a sparse Pauli error. Its key fact is that the entire joint marginal of pointers with cones avoiding a box is independent of the error in that box. [Delfosse, Beverland and Tremblay](https://arxiv.org/abs/2109.14599) · [Chu](https://arxiv.org/abs/2609.39705).

Lin, Anand and Brown use dynamic local toric checks and study sliding-window decoding under phenomenological and circuit-level noise. Guttentag and Gómez-Fonseca use sparse generator matrices to protect reports while keeping products of constant weight. The adversarial report-flip result here counts all bits under exact decoding of the sparse original syndrome. The hard weight and diameter tradeoff is stated for ideal measurements. [Dynamic local single-shot checks for toric codes](https://arxiv.org/html/2511.20576v1) · [Fault-Tolerant QLDPC Syndrome Measurement via LDGM Encoding](https://arxiv.org/abs/2605.25317).

## Random parity queries

Besselman, Guo, Göös, Maystre and Yuan establish randomized parity decision-tree direct sums for certain lower-bound methods, including one based on product distributions. The packed-box proof uses the stronger geometric restriction that a query can depend on only one witness box. Its independent sparse prior and joint decoding objective yield a logarithmic charge from recovering all occupied boxes, alongside a separate confidence bound from zero-transcript collisions. [Direct Sums for Parity Decision Trees](https://doi.org/10.4230/LIPIcs.CCC.2025.16).

## Coding and background

Gallager's parity-check ensemble partitions variables into equal or almost equal groups in independent layers. The [support theorem](../science/weight.md) uses this classical device with a different restriction. It calibrates the group size to the largest allowed physical stabilizer product and the presumed number of defects. The sparse-distance estimate uses the condition that every nonzero sparse difference must produce an odd parity in at least one bucket. [Gallager, Low-Density Parity-Check Codes](https://doi.org/10.1109/TIT.1962.1057683).

The toric code and its closed-cycle distance argument go back to Kitaev. The stabilizer language, binary CSS representation and controlled-Pauli measurement use the treatment in Gottesman's thesis. See the [Gottesman bridge](../learning/GOTTESMAN_BRIDGE.md) for the precise sections used here. [Kitaev](https://doi.org/10.1016/S0003-4916(02)00018-0) · [Gottesman](https://doi.org/10.7907/rzr7-dt72).

[Structured bibliography](references.bib)
