# Gottesman bridge

Use Daniel Gottesman's *Stabilizer Codes and Quantum Error Correction*, PhD thesis submitted to Caltech in 1997. The archive supplies the thesis and errata. The arXiv identifier is quant-ph/9705052v1. [Caltech record](https://thesis.caltech.edu/2900/) · [Archived thesis](https://thesis.caltech.edu/2900/2/THESIS.pdf) · [arXiv version](https://arxiv.org/abs/quant-ph/9705052v1)

## Read the parts that lead into this project

| Section | What to take from it | Where it enters the project |
|---|---|---|
| §1.3 | Binary linear codes, Hamming distance and the number of low-weight vectors | A tile's two candidate syndromes collide when their binary difference lies in the kernel of its parity matrix. |
| §§3.1–3.2 | Pauli commutation signs, shared stabilizer eigenspaces, degeneracy and distance | The check signs are determined by the Pauli error independently of the unknown logical state. Equal syndromes identify equivalent promised errors up to stabilizers and phase. |
| §§3.3–3.4 | CSS codes and binary coordinates for Pauli operators | Treat the vertex and plaquette checks as separate binary arrays before combining their reports. |
| §5.2 | Stabilizer measurements and the physical extraction of error information | Separate the observable being measured from the meter implementation and the possible propagation of faults. |

## Translate the notation

The thesis uses $`S`$ for the stabilizer group, $`T`$ for its code space and $`M_i`$ for generators. Here a vertex check $`A_v`$ is the tensor product of $`X`$ on the four edges incident to $`v`$. A plaquette check $`B_f`$ is the tensor product of $`Z`$ on the boundary of $`f`$. The support of an operator is the set of data edges on which it acts nontrivially.

For a Pauli error $`E`$, let $`s_j(E)`$ be zero if the check $`M_j`$ commutes with $`E`$ and one if it anticommutes. Every initial code state has eigenvalue $`+1`$ for $`M_j`$, so the corrupted state has eigenvalue $`(-1)^{s_j(E)}`$. These signs work for an encoded state entangled with a reference because the stabilizers act as the identity throughout the code space.

A binary row $`a`$ specifies the observable $`P_a=\prod_j M_j^{a_j}`$. Its sign on the corrupted state is $`(-1)^{a\cdot s(E)}`$, where the dot product is over $`\mathbb F_2`$. Prepare a meter in $`|+\rangle`$, apply controlled $`P_a`$ and measure the meter in the $`X`$ basis. The observed bit is the requested parity. Clifford basis changes and controlled Pauli gates realize this for an ideal routed meter. Each report gives one bit even when the observable acts on many data edges. [Measurement model](../science/model.md) · [Circuit implementations](../science/circuits.md)

## Work through one tile

Take four vertex checks $`A_0,A_1,A_2,A_3`$ around a square inside one tile. Give vertices numbered zero and two one color, and vertices numbered one and three a second color. For this example assume either no error or one $`Z`$ on an edge of this square. Such an error flips both endpoint checks.

Measure $`A_{0}\,A_{2}`$ and $`A_{1}\,A_{3}`$ first. Both signs are positive with no error. Both are negative for any of the four allowed faulty edges, so each color group contains one defect. Now measure $`A_2`$ and $`A_3`$. If $`A_2`$ is positive and $`A_3`$ is negative, the faulty edge joins vertices zero and three. The four measurements recover the four individual syndrome bits in that branch. This small tile shows how a presence report licenses coordinate queries. In a larger tile those queries use binary labels to identify a defect among many positions.

For two faults, choose opposite edges of the square. All four vertex checks flip and both group products return to positive. This example exposes a collision in the presence test. The full two-fault converse uses any deterministic adaptive strategy and freezes its list of queries on the zero-error branch. Two candidates with different full syndromes can agree on this list. Linearity then gives a fault with a nonzero full syndrome and a zero signature. [Fixed and adaptive readout](../science/readout-complexity.md)

For a randomized screen, choose a uniform subset of the four checks. If the tile has any defects, toggling the inclusion of one defect pairs each even-parity subset with an odd-parity one. A fixed wrong candidate therefore matches one stored random parity with probability one half. The extraction first collects these screening parities, then compares candidate syndromes from deterministic codes with them. The codes can be expanded until the true syndrome is within their sparse decoding radius. [Randomized readout and confidence](../science/randomized-readout.md)

## When the report itself is noisy

The ideal stabilizer algebra still yields a parity bit. The independent detector model flips that bit with probability $`p`$. Ignore the value of a fresh uniform mask: on a zero tile the report has mean $`p`$, whereas on any fixed nonzero tile it is fair. For the four-check example, this remains true even when opposite-edge errors cancel the deterministic color screen.

Keep a running log-likelihood ratio between those two Bernoulli laws. A quiet tile is rejected at a lower boundary, while a suspected occupied tile must cross a higher boundary to avoid accumulating false positives over the whole lattice. Reuse geometrically growing prefixes of random parity codes to find a candidate syndrome and compare it against an independently measured validation bank. The bank is separate from candidate generation so every hypothetical candidate has the claimed validation error; the global budget charges every report and counts the rare capped failure.

Stabilizer algebra and Hamming distance come from Gottesman's thesis; the subsequent sequential-hypothesis and likelihood bounds are separately credited to [Malloy and Nowak and the coding antecedents](../references/RELATED_WORK.md#independent-report-noise-and-sequential-screening). Compare the fixed-schedule KL identification bound with the adaptive posterior-product bound and see why the noise costs order $`\log L`$ per region for a fixed schedule at fixed range, but only a constant per region for fixed fault budget with adaptive screening. [Full proof](../science/noisy-readout.md).

## Connect the foundations to the bounds

The stabilizer formalism supplies the signs and their binary algebra. The project uses lattice geography to show how many independent regions a bounded-diameter report must distinguish. Matching edges give a family of physical errors with independently visible endpoints. Sparse parity matrices attain the readout order tile by tile. Entropy then accounts for a separate cost when report operators must also remain light.

The task asks for the syndrome of the state as the extractor received it. A circuit that repairs the state coherently and discards its work registers can succeed at physical recovery with no classical report in the one-fault model. Keep fixed-query counts, adaptive counts, native circuit depth and measurement noise separate. Continue with the [30-milestone map](MILESTONES.md) or the [proof routes](../science/README.md).

## What detector flips cost under a check-weight cap

Select all six checks of a small tile and flip two syndrome bits. Why can a product containing every selected check be blind to this change? Recompute the detection probability with a fair submask.

[Work through the argument](../science/noisy-weight.md) · [Check a finite case](../verification/check_noisy_weight.py)
