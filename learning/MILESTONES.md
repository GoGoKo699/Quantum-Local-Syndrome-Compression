# Project understanding map

This map contains 30 milestones. The first 12 build the language needed to express exact syndrome readout as a geometric measurement problem. The other 18 develop the sharp bounds, their physical realizations and their scope. Each phase closes by combining its local ideas into the resource question as a whole.

The single educational anchor is Daniel Gottesman's *Stabilizer Codes and Quantum Error Correction*. Its verified sections, notation, and a worked example are in the [Gottesman bridge](GOTTESMAN_BRIDGE.md). The [science overview](../science/README.md) provides the specialist routes.

| Part | Milestones | Connection |
|---|---|---|
| Background and preliminaries | [M01](#m01-encoded-state-and-data-qubits)–[M07](#m07-distance-and-equivalent-corrections) | Code spaces, periodic checks, faults and recovery |
| Background and preliminaries | [M08](#m08-a-product-check-as-a-parity-row)–[M12](#m12-the-reporting-problem) | Parity measurements, detection capacity and the reporting contract |
| Narrative and innovation | [M13](#m13-disjoint-endpoint-witnesses)–[M17](#m17-reading-the-fixed-schedule-frontier) | Matching and packing establish the fixed-schedule cost |
| Narrative and innovation | [M18](#m18-a-color-screen-for-one-fault)–[M22](#m22-the-two-fault-change-in-scaling) | Exact adaptive threshold and the randomized confidence law |
| Narrative and innovation | [M23](#m23-weight-limits-individual-reports)–[M26](#m26-adversarial-corruption-of-report-bits) | Weight costs and resilience to flipped reports |
| Narrative and innovation | [M27](#m27-readout-through-local-circuit-light-cones)–[M30](#m30-the-complete-resource-picture) | Native circuits, the output distinction and the full resource picture |

## Phase I — Background and preliminaries

### M01 Encoded state and data qubits

**Central question.** What state does the extraction circuit receive?

**Understanding target.** Locate the logical state in a code subspace of physical data qubits and allow an inaccessible reference to be entangled with it.

**Prerequisites.** None within this map.

**Conceptual connection.** The task must be defined for every encoded state. Its reported signs depend on the error while the encoded amplitudes remain available for recovery.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M02 Shared stabilizer eigenspace

**Central question.** Why can a check have a definite value on an unknown encoded state?

**Understanding target.** Read the code space as the simultaneous positive eigenspace of commuting Pauli generators and explain why checking a stabilizer reveals a sign shared throughout the space.

**Prerequisites.** [M01](#m01-encoded-state-and-data-qubits).

**Conceptual connection.** The same encoded state can carry an unknown logical qubit and a fully specified collection of check signs.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M03 Errors and commutation signs

**Central question.** How does a Pauli fault change a stabilizer readout?

**Understanding target.** Use commutation or anticommutation with a check to derive its eigenvalue on the corrupted state. Encode the negative sign by one binary digit.

**Prerequisites.** [M02](#m02-shared-stabilizer-eigenspace).

**Conceptual connection.** A fault turns a quantum measurement into a deterministic binary response without exposing the logical state.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M04 Vertex and plaquette checks

**Central question.** How does the toric code separate two kinds of error information?

**Understanding target.** Put one data qubit on each edge. Identify the vertex checks as products of $`X`$ and the plaquette checks as products of $`Z`$, and explain why the two families commute.

**Prerequisites.** [M02](#m02-shared-stabilizer-eigenspace), [M03](#m03-errors-and-commutation-signs).

**Conceptual connection.** The two check families give a pair of binary grids. Each group can be measured or processed by the same parity idea.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M05 The periodic lattice and support

**Central question.** Which geometry constrains a proposed measurement?

**Understanding target.** Find the actual support after multiplying checks and measure its diameter in the periodic lattice. Keep support diameter and number of acted-on qubits separate.

**Prerequisites.** [M04](#m04-vertex-and-plaquette-checks).

**Conceptual connection.** A sparse support can span a wide region. A support of bounded diameter fits a geometric neighborhood even when it is disconnected.

**Source pointers.** [Measurement model](../science/model.md), [Weight bounds](../science/weight.md).

### M06 Fault edges and defect endpoints

**Central question.** Which checks flip when an edge carries a Pauli fault?

**Understanding target.** Describe a $`Z`$ fault as two neighboring vertex defects and an $`X`$ fault as two neighboring plaquette defects. Combine both effects for a $`Y`$ fault and use binary cancellation for multiple edges.

**Prerequisites.** [M03](#m03-errors-and-commutation-signs), [M04](#m04-vertex-and-plaquette-checks), [M05](#m05-the-periodic-lattice-and-support).

**Conceptual connection.** A weight-$`t`$ fault contributes at most $`2t`$ defects in each sector, even when defect pairs overlap or straddle a tile boundary.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M07 Distance and equivalent corrections

**Central question.** Why does the full syndrome suffice to find a Pauli correction?

**Understanding target.** Explain why two faults of weight at most $`t`$ with equal syndrome differ by a stabilizer up to phase when $`2t\lt L`$. Identify the role of the toric-code distance $`L`$.

**Prerequisites.** [M02](#m02-shared-stabilizer-eigenspace), [M06](#m06-fault-edges-and-defect-endpoints).

**Conceptual connection.** The decoder may choose one consistent representative for recovery while several physical errors can have the same syndrome.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M08 A product check as a parity row

**Central question.** How can one binary measurement report a parity of many elementary checks?

**Understanding target.** Compute the product eigenvalue from the elementary signs and represent the outcome as the binary dot product between a row and the syndrome.

**Prerequisites.** [M03](#m03-errors-and-commutation-signs), [M06](#m06-fault-edges-and-defect-endpoints).

**Conceptual connection.** Measuring a product gives one requested parity directly. The circuit can extract compressed information without first measuring every elementary check.

**Source pointers.** [Measurement model](../science/model.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M09 The controlled-Pauli meter

**Central question.** Which gates convert an observable's sign into a meter bit?

**Understanding target.** Explain why a meter prepared in the positive $`X`$ eigenstate records the sign after controlled-Pauli interactions and an $`X`$ readout.

**Prerequisites.** [M02](#m02-shared-stabilizer-eigenspace), [M08](#m08-a-product-check-as-a-parity-row).

**Conceptual connection.** The parity row specifies the logical action of the meter. Physically implementing it requires routing through the data support and operating on each supported edge.

**Source pointers.** [Circuit proof and accounting](../science/circuits.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M10 Sparse records and binary distance

**Central question.** When can parities distinguish all sparse lists of defects?

**Understanding target.** Relate a collision between two sparse binary vectors to a nonzero sparse vector in the kernel of the parity matrix.

**Prerequisites.** [M06](#m06-fault-edges-and-defect-endpoints), [M08](#m08-a-product-check-as-a-parity-row).

**Conceptual connection.** A bound on defect counts turns a quantum extraction design into a distance condition on a classical linear map.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M11 Counting and entropy of reports

**Central question.** What limits the information in one binary readout?

**Understanding target.** Explain the two-outcomes-per-bit count and why a bit that almost always returns zero carries little entropy under a chosen witness ensemble.

**Prerequisites.** [M08](#m08-a-product-check-as-a-parity-row), [M10](#m10-sparse-records-and-binary-distance).

**Conceptual connection.** Counting gives a bound for arbitrary binary outputs. Entropy refines it when every measured support hits only a small fraction of possible faults.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Weight bounds](../science/weight.md).

### M12 The reporting problem

**Central question.** What must an extractor provide, and which costs can be compared?

**Understanding target.** State the allowed pre-extraction fault budget, ideal operation assumptions, full classical syndrome output, maximum product diameter and measured bit count.

**Prerequisites.** [M05](#m05-the-periodic-lattice-and-support), [M07](#m07-distance-and-equivalent-corrections), [M09](#m09-the-controlled-pauli-meter), [M10](#m10-sparse-records-and-binary-distance), [M11](#m11-counting-and-entropy-of-reports).

**Conceptual connection.** Separate direct product measurements, circuit depth, and physical recovery. The rest of the map asks which resources the same reporting task requires under each interface.

**Source pointers.** [Measurement model](../science/model.md), [Scientific overview](../science/README.md).

## Phase II — Narrative and innovation

### M13 Disjoint endpoint witnesses

**Central question.** How can one small region contain many physically distinct syndromes?

**Understanding target.** Choose a matching of data edges. Associate each subset with the set of its endpoint defects and show that different subsets give different syndromes.

**Prerequisites.** [M06](#m06-fault-edges-and-defect-endpoints), [M07](#m07-distance-and-equivalent-corrections), [M11](#m11-counting-and-entropy-of-reports), [M12](#m12-the-reporting-problem).

**Conceptual connection.** Matching edges turn the abstract count of sparse binary vectors into a family of allowed physical faults.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M14 Geometric packing of regions

**Central question.** Why must the extractor budget reports across the whole lattice?

**Understanding target.** Space witness regions farther apart than the diameter limit so that one product support can meet at most one region. Assign relevant rows to the region they can see.

**Prerequisites.** [M05](#m05-the-periodic-lattice-and-support), [M12](#m12-the-reporting-problem), [M13](#m13-disjoint-endpoint-witnesses).

**Conceptual connection.** Each separated region requires its own distinguishing capacity, even when an adversary places all faults in only one region.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M15 The local counting lower bound

**Central question.** How many rows must see each region?

**Understanding target.** Count allowed subsets of matching edges and take the binary logarithm. Interpret both the sparse regime and saturation when the local witness size is comparable to the fault budget.

**Prerequisites.** [M10](#m10-sparse-records-and-binary-distance), [M11](#m11-counting-and-entropy-of-reports), [M13](#m13-disjoint-endpoint-witnesses), [M14](#m14-geometric-packing-of-regions).

**Conceptual connection.** Summing the per-region requirement gives a uniform lower bound that grows with the number of separated regions.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M16 Compressing the syndrome tile by tile

**Central question.** What fixed schedule matches the geometric lower bound?

**Understanding target.** Partition the two check grids into tiles with room for check support. Measure parity rows that distinguish all locally sparse defect vectors, then decode the tiles and assemble the global syndrome.

**Prerequisites.** [M05](#m05-the-periodic-lattice-and-support), [M08](#m08-a-product-check-as-a-parity-row), [M10](#m10-sparse-records-and-binary-distance), [M15](#m15-the-local-counting-lower-bound).

**Conceptual connection.** The construction exploits exactly the same locality and sparsity that constrain the packed converse. Direct measurements of elementary checks cover the dense local limit.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M17 Reading the fixed-schedule frontier

**Central question.** What changes as the allowed measurement diameter grows?

**Understanding target.** Interpret the number of tiles and the number of reports per tile in the fixed-schedule order. Compare a diameter of constant lattice scale with diameter on the scale of the torus.

**Prerequisites.** [M14](#m14-geometric-packing-of-regions), [M15](#m15-the-local-counting-lower-bound), [M16](#m16-compressing-the-syndrome-tile-by-tile).

**Conceptual connection.** More range gives each row access to a larger area and can reduce repeated local budgets. This statement prices reports, while a gate schedule prices a different resource.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Circuit proof and accounting](../science/circuits.md).

### M18 A color screen for one fault

**Central question.** Why can a tile's color parity certify a defect for one fault?

**Understanding target.** Properly color each check graph and explain why any tile and color group then contains at most one defect. Account for odd periodic lattices and a single $`Y`$ error.

**Prerequisites.** [M04](#m04-vertex-and-plaquette-checks), [M06](#m06-fault-edges-and-defect-endpoints), [M08](#m08-a-product-check-as-a-parity-row), [M16](#m16-compressing-the-syndrome-tile-by-tile).

**Conceptual connection.** Endpoint adjacency within a sector prevents cancellation in one group. A positive parity can safely skip the corresponding location procedure.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M19 Querying the remaining coordinates

**Central question.** Which extra signs turn presence into location?

**Understanding target.** Use parity queries of subsets picked by binary location labels to decode the unique defect in a flagged group. Count the maximum number of groups that can be flagged.

**Prerequisites.** [M08](#m08-a-product-check-as-a-parity-row), [M16](#m16-compressing-the-syndrome-tile-by-tile), [M18](#m18-a-color-screen-for-one-fault).

**Conceptual connection.** The first stage samples every group. The second stage spends location bits only where the fault actually left a defect.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Gottesman bridge](GOTTESMAN_BRIDGE.md).

### M20 The one-fault adaptive optimum

**Central question.** Which two costs remain unavoidable even after feedback?

**Understanding target.** Use the no-error path to show that all separated regions must be checked and use the number of available single-fault syndromes to bound the decision-tree depth.

**Prerequisites.** [M13](#m13-disjoint-endpoint-witnesses), [M14](#m14-geometric-packing-of-regions), [M17](#m17-reading-the-fixed-schedule-frontier), [M19](#m19-querying-the-remaining-coordinates).

**Conceptual connection.** Coverage and location explain the sum of tile and logarithmic costs, matching the two-stage procedure.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M21 Freezing the no-error path

**Central question.** How can a proof count rows when later queries depend on earlier signs?

**Understanding target.** Fix the queries followed by the zero syndrome. Find two witnesses whose full syndromes differ and whose signatures agree on that list, then use induction to show that their product follows the same path.

**Prerequisites.** [M08](#m08-a-product-check-as-a-parity-row), [M13](#m13-disjoint-endpoint-witnesses), [M14](#m14-geometric-packing-of-regions), [M20](#m20-the-one-fault-adaptive-optimum).

**Conceptual connection.** A deterministic strategy still has a fixed zero-fault branch. With randomized rows, fix the coins first and count how often pairs of witnesses collide. Comparing success on the zero fault and the pair difference turns that collision probability into a confidence cost. [Confidence converse](../science/randomized-readout.md#confidence-costs-in-every-box)

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md).

### M22 The two-fault change in scaling

**Central question.** Why does exact adaptivity lose its saving at two possible faults, and how does a permitted failure probability restore it?

**Understanding target.** Apply the no-error-path argument to witnesses with half the fault budget. Then calculate how many random parity masks suffice to reject a fixed wrong candidate, and explain why the same masks can be reused across all sparse-code radii.

**Prerequisites.** [M15](#m15-the-local-counting-lower-bound), [M17](#m17-reading-the-fixed-schedule-frontier), [M20](#m20-the-one-fault-adaptive-optimum), [M21](#m21-freezing-the-no-error-path).

**Conceptual connection.** A collision witness defeats a short exact deterministic tree. Private masks spread the collisions over coin choices. Joint recovery across all occupied tiles sets the confidence needed in each screen.

**Source pointers.** [Fixed and adaptive readout](../science/readout-complexity.md), [Randomized construction and converse](../science/randomized-readout.md).

### M23 Weight limits individual reports

**Central question.** Why can a light measured product cost additional readouts?

**Understanding target.** For a uniform matching-edge fault subset, bound the chance that a report is one by the fraction of witness edges in its physical support. Apply binary entropy to each query.

**Prerequisites.** [M05](#m05-the-periodic-lattice-and-support), [M11](#m11-counting-and-entropy-of-reports), [M13](#m13-disjoint-endpoint-witnesses), [M15](#m15-the-local-counting-lower-bound).

**Conceptual connection.** The bound counts actual nonidentity data factors after cancellations and translates a support cap into an information budget.

**Source pointers.** [Weight bounds](../science/weight.md).

### M24 Parity buckets respect the support cap

**Central question.** How can a compressed schedule keep every measured product light?

**Understanding target.** Group a tile's checks into bounded-size buckets after choosing several partitions. Understand why an undetected even difference must pair its occupied positions inside buckets.

**Prerequisites.** [M10](#m10-sparse-records-and-binary-distance), [M16](#m16-compressing-the-syndrome-tile-by-tile), [M23](#m23-weight-limits-individual-reports).

**Conceptual connection.** The size cap bounds physical support, and independent partitions reduce the chance that all sparse differences evade detection. Together they match the support-aware converse.

**Source pointers.** [Weight bounds](../science/weight.md).

### M25 The aggregate support cost

**Central question.** How much support must a readout-efficient fixed schedule use in total?

**Understanding target.** Combine the regional entropy bound with an outcome count near its optimum, and compare its implied total support with the bucket construction's support cost.

**Prerequisites.** [M17](#m17-reading-the-fixed-schedule-frontier), [M23](#m23-weight-limits-individual-reports), [M24](#m24-parity-buckets-respect-the-support-cap).

**Conceptual connection.** A schedule that drastically reduces reports can pay more total data touches for direct products. Reusing a coherently extracted syndrome changes the circuit accounting.

**Source pointers.** [Weight bounds](../science/weight.md), [Circuit proof and accounting](../science/circuits.md).

### M26 Adversarial corruption of report bits

**Central question.** What changes if a limited number of reports are flipped?

**Understanding target.** Relate exact decoding of adversarially corrupted report strings to Hamming separation. For independent flips, evaluate the null versus occupied tile Bernoulli laws, compare asymmetric sequential boundaries and identify the separate nested parity-code/validation-bank costs. Bound the probability of exceeding a hard screen cap, rather than treating expected length as a worst-case budget.

**Prerequisites.** [M10](#m10-sparse-records-and-binary-distance), [M14](#m14-geometric-packing-of-regions), [M19](#m19-querying-the-remaining-coordinates), [M21](#m21-freezing-the-no-error-path).

**Conceptual connection.** A fixed schedule pays a noisy localization cost through KL and Fano; adaptivity instead incurs joint sparse-support and confidence costs from posterior factorization and transcript KL. The independent noisy and adversarial laws both assume ideal extraction gates and fixed incoming data errors. They leave a separate question about faults generated during extraction.

**Source pointers.** [Adversarial flips of terminal reports](../science/readout-complexity.md#adversarial-flips-of-terminal-reports), [Independent noisy-report frontier](../science/noisy-readout.md).

### M27 Readout through local circuit light cones

**Central question.** Why does a readout lower bound extend beyond explicitly measuring product checks?

**Understanding target.** Identify terminal pointers whose backward light cones avoid a witness region. Use their common joint marginal to condition on one outside transcript and count the remaining possible strings.

**Prerequisites.** [M09](#m09-the-controlled-pauli-meter), [M11](#m11-counting-and-entropy-of-reports), [M14](#m14-geometric-packing-of-regions), [M15](#m15-the-local-counting-lower-bound).

**Conceptual connection.** Individual marginal independence would leave a loophole through correlations. Joint conditioning closes it for fixed local circuits with a full syndrome report.

**Source pointers.** [Circuit proof and accounting](../science/circuits.md).

### M28 Compiling the readout locally

**Central question.** How can a native circuit realize a tile's parity rows?

**Understanding target.** Follow coherent extraction, local routing, parity computation, and pointer measurement. Track work qubits, depth and classical reports as separate costs.

**Prerequisites.** [M09](#m09-the-controlled-pauli-meter), [M16](#m16-compressing-the-syndrome-tile-by-tile), [M24](#m24-parity-buckets-respect-the-support-cap), [M25](#m25-the-aggregate-support-cost), [M27](#m27-readout-through-local-circuit-light-cones).

**Conceptual connection.** Both a routed meter and a circuit that reuses coherent check information can realize the same parity algebra. Their gate and depth costs differ.

**Source pointers.** [Circuit proof and accounting](../science/circuits.md).

### M29 An exact physical correction with no report

**Central question.** How can a circuit repair a fault without producing the required syndrome string?

**Understanding target.** Use the two adjacent defect bits to control a correcting Pauli for the unique erroneous edge in each active sector, then release the work registers.

**Prerequisites.** [M06](#m06-fault-edges-and-defect-endpoints), [M07](#m07-distance-and-equivalent-corrections), [M12](#m12-the-reporting-problem), [M27](#m27-readout-through-local-circuit-light-cones), [M28](#m28-compiling-the-readout-locally).

**Conceptual connection.** This directly distinguishes a corrected state from a classical description of the incoming error. The reporting lower bound concerns the second output.

**Source pointers.** [Measurement model](../science/model.md), [Circuit proof and accounting](../science/circuits.md).

### M30 The complete resource picture

**Central question.** Which conclusion applies to a given hardware or decoding interface?

**Understanding target.** Connect fault budget, periodic geometry, report diameter, Pauli support, adaptivity, success probability, independent report noise, physical routing, and the requested output. Explain why at fixed range the independent-noise fixed reader pays an extra logarithmic cost which the adaptive reader avoids, and identify the assumptions behind each optimal rate.

**Prerequisites.** [M12](#m12-the-reporting-problem), [M17](#m17-reading-the-fixed-schedule-frontier), [M22](#m22-the-two-fault-change-in-scaling), [M25](#m25-the-aggregate-support-cost), [M26](#m26-adversarial-corruption-of-report-bits), [M27](#m27-readout-through-local-circuit-light-cones), [M28](#m28-compiling-the-readout-locally), [M29](#m29-an-exact-physical-correction-with-no-report).

**Conceptual connection.** Use the fixed-schedule, exact and randomized adaptive, support-aware and circuit results as matched answers to their respective resource questions, and recognize the separate scope of finite checks.

**Source pointers.** [Scientific overview](../science/README.md), [Fixed and adaptive readout](../science/readout-complexity.md), [Randomized readout](../science/randomized-readout.md), [Independent noisy readout](../science/noisy-readout.md), [Weight bounds](../science/weight.md), [Circuit proof and accounting](../science/circuits.md), [Finite verification](../verification/README.md).
