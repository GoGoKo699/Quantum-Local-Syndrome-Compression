# Finite verification

From the repository root, run the following command with Python 3.10 or later.

```bash
python3 verification/run_all.py
```

The runner uses the Python standard library. It computes products of ideal Pauli stabilizers and derives readout bits from their commutation with the specified data errors.

| Check | Exhaustive scope | Expected result |
| --- | --- | --- |
| Toric CSS checks and two-stage readout | Every lattice size from 4 to 16, every tile side from 1 to the lattice side, and every single-edge `X`, `Y`, and `Z` input error | 110,760 single-Pauli cases pass. The runner also checks the identity input at every tile size, all star–plaquette commutators, and the two relations obtained by multiplying all checks in a sector. |
| Zero-transcript collisions | Every binary two-row matrix on 2 through 7 pairwise disjoint horizontal edges of an 8-by-8 torus | 21,840 matrices checked. For each of the 21,828 matrices with a collision among the identity and one-error signatures, the corresponding error of weight one or two has two zero readout bits and a nonzero full star syndrome. |
| Compressed block and terminal bit flips | Every syndrome of weight at most two on a 15-check block, with an 8-bit binary BCH parity map and a 12-bit map formed using a shortened Hamming code | The 121 ideal signatures are distinct. The 12-bit signatures have minimum distance 3, with 1,573 distinct observations from zero or one terminal bit flip. Both maps are also implemented as check products on a 3-by-5 tile of an 8-by-8 torus and checked against every single-edge error in each CSS sector. |
| Random masks and sparse candidates | Every nonzero syndrome on one through eight checks and every mask for each | Half the masks give odd parity for each nonzero syndrome. The nested code recovers all patterns with a separating screen. A seven-check example tests both rejection and acceptance of a wrong first-radius candidate. |
| Independent terminal-noise likelihood fixtures | Twelve pairs of distinct two-bit vectors with three fresh masks; 64 six-report adaptive transcripts on three witness boxes; exact-rational sequential stopping probabilities with thresholds 1/32 and 32 | The Bhattacharyya identities match to numerical tolerance; posterior factorization and box-likelihood bounds hold exactly; both wrong-boundary probabilities including the unresolved mass at cap are at most 1/32. |
| Full randomized extraction | All Pauli inputs of weight at most two on a 5-by-5 torus, with one fixed set of seeded masks | 11,176 inputs are exercised using physical check products. The measured supports obey diameter four and every execution meets the branch budget. The runner reports missed syndromes under that seed. |

The two-stage test includes odd and even tori, wraparound edges, and tile sides that leave smaller tiles at the boundary. It checks the actual presence and conditional label products against syndrome coordinates computed from edge endpoints. For the compressed example, the BCH columns are `(u, u^3)` for nonzero `u` in `GF(16)` with irreducible polynomial `x^4 + x + 1`. The composed terminal map defines twelve measured products directly so its redundancy remains available when a reported bit flips.

The fixed seed tests execution through both CSS sectors and the cap on measured rows. It does not estimate a worst-case failure probability from a single seed. The [confidence proof](../science/randomized-readout.md#screen-tiles-and-decode-increasing-sparsities) provides the guarantee for independently drawn fair masks.

These checks cover finite readout instances with ideal extraction and, in the coded-report example, a specified terminal bit flip. The independent-report fixtures also check the finite identities in the hard-cap noisy model. The proofs in the science notes establish asymptotic scaling. The runner models Pauli products rather than native gate routing, and it assumes data faults occur before extraction.

The [independent report-noise theorem](../science/noisy-readout.md) is supported by a separate standard-library likelihood fixture, also called by the main runner. It checks pairwise likelihood comparisons, exact adaptive Bayesian factorization, and the sequential stopping law at crossover probability one quarter. These small checks do not estimate the asymptotic cap, verify gate-level noisy hardware, or replace the general probability and information inequalities.
