# Reproduce the finite checks

Run from the repository root with Python 3. No third-party packages are required.

```sh
python3 verification/verify_detuning.py
```

- **Charge counts.** Enumerates all binary strings at 4, 6 and 10 slots and compares their charge counts with the dynamic program. Checks the total count and weighted-sum variance at each Hamming weight. The largest four-slot joint charge sector is two-dimensional, with codewords `1001` and `0110`.
- **Channel entries.** Computes small instances by direct averaging over phase and frequency offset. The Gaussian and triangular averages check both the sector-preserving and sector-erasing cases.
- **Fixed-error coding.** At 32 slots, constructs central weighted-sum intervals for three detuning scales at target fidelity 0.95. It computes their dimensions and fidelities, evaluates the uniform bounded-offset guarantee, and computes the Gaussian and triangular row-sum upper bounds on logical dimension. The implementation uses floating-point arithmetic for the fidelity and row sums.
- **Critical regime.** At 16, 32 and 64 slots with fixed critical scale 3, compares the full middle-weight fidelity and the largest eigenvalue of its normalized Gaussian kernel with the two Gaussian limits. A positive-vector ratio check brackets the finite matrix eigenvalue up to numerical rounding.

The finite examples check identities and make the size of the bounds visible. The proofs of the uniform asymptotic law and the critical limits are in the [coding account](../science/coding.md) and [crossover account](../science/crossover.md).

The complete rank and unrank check uses only Python's standard library.

```sh
python3 verification/check_rank.py
```

It enumerates 166 bands and verifies both directions of the basis map on 15,870 words, including words outside the selected code. It checks the classical bijection and invalid-word handling used by the reversible construction.

The detuning verifier also checks exact trace-preserving normalization of the flagged encoder numerically in a ten-slot block, evaluates its unconditional entanglement fidelity, and compares it with the finite row-sum converse. This check concerns the finite construction. The limiting optimality argument is in the [critical-scale proof](../science/crossover.md).

## Polynomial phase drift

The extended check also requires only Python 3 and its standard library.

```sh
python3 verification/verify_polynomial.py
```

It compares the full moment-count dynamic program with explicit words through degree three at small sizes, evaluates covariance identities exactly, and checks the eight-slot chirp-insensitive pair and determinants of the limiting affine and chirped covariance matrices. For chirp, the maximal joint sector sizes at 8, 12, 16, 20 and 24 slots are 2, 5, 22, 98 and 617 respectively. Their normalized values can be compared with the limiting constant 47.214680556; the small sizes do not demonstrate the asymptotic theorem.

At nine slots it selects a simultaneous band for ten coefficient-width cases, including zero widths, a missing intermediate degree and different active subsets. It verifies both basis-map directions and invalid words, checks the pairwise coherence lower bound under Gaussian widths and bounded coefficient corners, and checks the upper row-sum inequality for Gaussian and triangular laws. The worst-case box guarantee for interior coefficients follows from the analytical total-phase bound; corner tests alone would not prove it. Exact rational tests verify the finite-difference identity and energy inequality in 580 cases.

The finite checks do not establish the sharp asymptotics, the arbitrary-CPTP converse, or actual laboratory fidelity; those claims and their assumptions are in the [polynomial coding theorem](../science/polynomial-drift.md) and [uniform lattice count](../science/polynomial-moments.md).

## When drift coefficients are correlated

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.
