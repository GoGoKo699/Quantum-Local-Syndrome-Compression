# Reporting the syndrome of sparse Pauli errors

An encoded memory can need an explicit syndrome for diagnosis or a Pauli-frame update. The elementary toric-code readout produces two bits per lattice cell before any classical compression. This project asks how many bits the apparatus itself must measure when it knows an upper bound on the number of faulty data qubits and can only measure operators of bounded spatial extent.

## Lattice, input and output

Place a data qubit on each edge of an $`L\times L`$ periodic square lattice. At each vertex $`v`$, the star $`A_v`$ is the product of $`X`$ on its incident edges. At each plaquette $`f`$, $`B_f`$ is the product of $`Z`$ on its boundary. The code is the common $`+1`$ eigenspace. Its distance is $`L`$ because every nontrivial logical cycle winds around the torus. The encoded state can be arbitrary and can be entangled with an external reference.

The input to extraction is this encoded state after a Pauli $`E`$ on at most $`t`$ data qubits. We take $`L\ge5`$ and $`1\le t\lt L/2`$. The decoder knows the error budget and lattice, but starts without an error flag or a syndrome. Its classical output must specify the two full lists of violated elementary checks, or a Pauli frame with the same syndrome. A frame is a classical specification of a Pauli operator that can be tracked or physically applied.

The full syndrome is sufficient for exact correction in this regime. If two admissible errors share it, their product commutes with every check and has weight at most $`2t\lt L`$. It acts on the code as a stabilizer up to an irrelevant phase. Conversely, two different syndromes cannot have the same correcting Pauli, since adding a fixed Pauli shifts both syndromes by the same binary vector.

A single $`Z`$ creates two adjacent star defects, and a single $`X`$ creates two adjacent plaquette defects. A $`Y`$ creates both pairs. Thus each list has Hamming weight at most $`2t`$. Defects can cancel when different Pauli factors touch the same check.

## Measurement interface

A direct query measures one stabilizer product with support diameter at most $`R`$ and returns its sign as one bit. The distance is the lattice shortest-path distance on data-edge locations, up to constant changes in the location convention. Take $`R`$ at least the elementary check diameter and at most $`L`$. The asymptotic statements are uniform for $`4\le R\le L`$ in lattice units. The measured observable is the product after removing factors that cancel. Its weight is the number of physical data qubits on which it acts.

Each query is a linear parity of the elementary syndrome. The state after a fixed Pauli fault is a joint eigenstate, so ideal product measurements preserve the unknown logical state. A fixed schedule chooses all products before any measurements. A deterministic adaptive schedule chooses each subsequent product using previous bits. A [randomized adaptive schedule](randomized-readout.md) also uses private coins, independent of the input fault, and reports the full syndrome with probability at least $`1-\delta`$ for each fixed allowed input. Its query budget is still the longest branch, including all coin choices. The measurement count is the worst case over all errors and, when specified, reported-bit corruptions. In the [independent-noise model](noisy-readout.md) each ideal report flips independently with fixed known crossover probability $`0\lt p\lt1/2`$; aborting at a deterministic report cap is a counted failure. This model prices recovery of the full pre-extraction syndrome, not mitigation of damage caused by extraction itself. Classical processing and communication to choose and decode the products are separate resources. No locality or latency bound on that processing is included in the direct-query count.

For these query theorems, $`B=(L/R)^2`$ is the number of tiles up to constants, and $`s=\min(t,R^2)`$ is the local sparsity parameter up to constants. Logarithm bases affect only constants. Rounding tile sizes and taking one tile at macroscopic range do not change the scaling.

## Circuit interface

The circuit comparison allows arbitrary fixed local unitary processing followed by binary measurements of individual output pointers, with the full original syndrome still required as classical output. Local gates propagate by at most a fixed lattice distance per layer. The charged measurements include every terminal pointer readout used by the decoder. Clean workspace and depth are accounted for independently in the constructions. The pointer converse allows correlations among the output bits.

A device that only needs to restore the encoded state has a different output contract. It may coherently infer and remove a fault without spending a measured bit. The [circuit account](circuits.md) gives an explicit example and the locality bound for devices that report the original syndrome.
