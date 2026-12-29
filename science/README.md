# Scientific account

1. [The model](model.md) defines the slot and oscillator assumptions, the two noise criteria and the logical fidelity.
2. [Coding at fixed error](coding.md) counts the admissible strings, proves the arbitrary-code converse and derives the exact zero-error optimum.
3. [The critical scale](crossover.md) computes the limiting Gaussian operator norm and shows where the fidelity converse is attainable.
4. [The reversible circuit](circuit.md) gives rank and unrank procedures, hardwired gate and workspace counts, and the action of the decoder on off-code words.
5. [Polynomial phase drift](polynomial-drift.md) gives the hierarchy for chirp and every fixed finite degree, including a simultaneous-band construction and arbitrary-code converse.
6. [Occupation-moment counts](polynomial-moments.md) proves the uniform lattice bound and exact constant for any selected moment vector.
7. [Affine drift in Kerr estimation](affine_kerr_application.md) transfers the two exact cancellation constraints to a fixed-photon probe.

See [related work](../references/RELATED_WORK.md) for the source of inherited arguments and [verification](../verification/README.md) for the finite checks.

## When drift coefficients are correlated

For any joint set of polynomial phase coefficients at fixed degree, the [packing law](extension.md) gives redundancy log₂ K up to a bounded term at fixed entanglement error. K counts distinguishable patterns at the resolution of the block. A random partition of the binary strings supplies the encoder.
