# Science

Start with [the model and output contract](model.md). The central result is a sharp readout lower bound with a matching stabilizer-product construction. The same local packing argument explains why deterministic adaptivity saves measurements for a single possible fault but loses that worst-case advantage as soon as two faults are allowed. Randomized screening restores the advantage at fixed confidence. With independent terminal report flips, the adaptive reader can also avoid the extra logarithmic localization overhead of a fixed schedule.

| Question | Proof route |
| --- | --- |
| How many binary measurements are necessary at a given range? | [Readout complexity](readout-complexity.md) |
| How does failure probability change the ideal adaptive query budget? | [Randomized readout](randomized-readout.md) |
| How do independently flipped reports change the hard-cap frontier? | [Noisy readout](noisy-readout.md) |
| How do per-product and total measured Pauli weights affect that count? | [Measured support](weight.md) |
| What can a bounded-depth local circuit report? | [Native circuits and the pointer converse](circuits.md) |
| What changes when extraction itself can introduce a data fault? | [Fault timing and the reporting target](fault-timing.md) |
| Which tools and models are inherited? | [Related work](../references/RELATED_WORK.md) |
| Which finite examples can be reproduced? | [Verification](../verification/README.md) |
