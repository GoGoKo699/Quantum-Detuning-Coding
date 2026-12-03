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
