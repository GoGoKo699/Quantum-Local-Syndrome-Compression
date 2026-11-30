# Fault timing and the reporting target

The [readout theorem](readout-complexity.md) allows an exact decoder to protect its output against adversarial flips of measured bits. A fault that acts on data during extraction changes the physical meaning of the requested output. There is an obstruction if the decoder must recover the syndrome at the input boundary exactly.

## An indistinguishable pair of histories

Take a fixed Clifford extraction circuit made of ideal stabilizer preparations, Clifford gates and pointer measurements. Assume all measurements before the first data-coupling gate act on ancillas only. The fault model allows an arbitrary Pauli on the output wires of a faulty gate. Choose a data qubit and let $`G`$ be the first Clifford gate that acts on it. Choose a one-qubit error $`E`$ there with nonzero syndrome.

Compare two histories. In the first, $`E`$ occurs on the input and the entire extraction is ideal. In the second, the input is clean and gate $`G`$ is followed by the fault $`GEG^\dagger`$. This is a Pauli supported on the wires of that gate. Every earlier operation acts on other wires, so $`E`$ commutes with it. On each common earlier measurement branch, the postgate states coincide by the identity

``` math
G E = (G E G^\dagger)G .
```

The rest of the circuit produces the same joint state and classical distribution in both histories. The requested original syndromes differ. Consequently exact original-syndrome reporting is impossible in this fault model, even for just one fault in total. If a circuit chooses gates adaptively, the same obstruction applies to a fixed first data-coupling gate after any fixed positive-probability ancilla-only branch, under the corresponding worst-case branch fault model.

## What a fault-tolerant task can demand

The two histories have the same postgate data state. An output requirement such as physically restoring a logical state up to a bounded residual data error is compatible with them. Fault-tolerant syndrome extraction can also use a space–time record and a convention that regards some circuit-induced data faults as part of the effective error.

The exact report-flip bounds apply to errors in measured bits with no data effect, including readout faults modeled by that classical channel. For hardware faults that spread onto data, a residual-error or space–time decoding criterion is needed. The [related-work account](../references/RELATED_WORK.md) connects these guarantee choices to weakly fault-tolerant compression and noisy local syndrome schedules.
