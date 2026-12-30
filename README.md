# Quantum Detuning Coding

How many qubits can a lossless block carry when the oscillator phase, frequency offset and chirp are unknown? Their uncertainty begins to cost redundancy at different scales: a frequency offset at $`n^{-3/2}`$ and a chirp at $`n^{-5/2}`$.

In $`n`$ labeled qubit slots, let the phase in slot $`i`$ be $`\theta+\sum_{j=1}^q\omega_j\binom{i}{j}`$, with fixed polynomial degree $`q`$. For coefficient widths $`\sigma_j=n^{-\beta_j}`$, $`\beta_j\ge0`$, and fixed entanglement infidelity $`\varepsilon`$, the optimal logical dimension satisfies

```math
n-\log_2 M_\varepsilon^*
=\left[\frac12+\sum_{j=1}^q\max\{0,j+1/2-\beta_j\}\right]\log_2 n
+O_{q,\varepsilon}(1).
```

The [polynomial-drift theorem](science/polynomial-drift.md) is uniform in the widths. It covers independent Gaussian coefficients and a worst-case coefficient box, and its converse allows arbitrary encoders and decoders, including in-block pilots. The explicit code keeps one weight and a narrow interval of each occupation moment. Reversible rank and unrank provide polynomial-size circuits for each fixed degree, with hardwired classical counts and no coherent random-access memory.

| Uncertainty at fixed error | Redundancy, up to a bounded term |
| --- | --- |
| Common phase alone | $`\tfrac12\log_2 n`$ |
| Constant-width frequency offset | $`2\log_2 n`$ |
| Constant-width chirp, no frequency offset | $`3\log_2 n`$ |
| Constant-width frequency offset and chirp | $`\tfrac92\log_2 n`$ |

At zero error any positive-width coefficient requires an exact occupation-moment constraint. For nonzero frequency and chirp uncertainties the optimal exact dimension is asymptotic to

```math
M_0^*\sim\frac{192\sqrt{15}}{(2\pi)^{3/2}}\frac{2^n}{n^{9/2}}.
```

[Joint moment counts and the lattice local limit](science/polynomial-moments.md) derive the leading constant and the uniform counts used by the converse.

## When drift coefficients are correlated

For any joint set of polynomial phase coefficients at fixed degree, the [packing law](science/extension.md) gives redundancy log₂ K up to a bounded term at fixed entanglement error. K counts distinguishable patterns at the resolution of the block. A random partition of the binary strings supplies the encoder.

[Worked exercise](learning/milestones.md) · [Finite check](verification/check_extension.py)

## Affine drift and the critical window

With an unknown common phase and only the frequency offset $`\omega_1`$ uncertain, the redundancy reduces to $`\max\{1/2,2-\beta_1\}\log_2 n+O_\varepsilon(1)`$. The [affine coding theorem](science/coding.md) gives uniform bounds even off the power-law scales. Its rank and unrank circuits use $`O(n^5)`$ elementary gates each under the stated all-to-all connectivity and hardwired table convention.

At the affine Gaussian scale $`\sigma=a n^{-3/2}`$, the optimal dimension divided by the middle-weight dimension converges to $`\Lambda(a)/\tau`$ for target entanglement fidelity $`0\lt\tau\le\Lambda(a)`$, where $`\Lambda(a)=2/(1+\sqrt{1+a^2/12})`$. A weighted encoder uses several distinguishable Hamming-weight sectors to reach the converse. The exact constant above that fidelity threshold remains open. The exact critical-window formula is not extended here to multiple uncertain coefficients.

## Sister project

The same two conserved occupation moments cancel affine phase drift in a train of Kerr queries. [Kerr Phase Query Thresholds](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/main/science/affine_phase_drift.md) uses this cancellation to estimate the nonlinear phase with five forward calls. The [Kerr application](science/affine_kerr_application.md) shows how the qubit constraints transfer to the optical experiment.

## One recovery for every input and every drift

Requiring a small diamond distance for every allowed polynomial drift costs only a bounded number of additional qubits at fixed tolerance. A single decoder can preserve coherent superpositions of all the encoded words, even for drift sets containing many separated clusters. [Proof and example](science/uniform-protection.md)

## Read and reproduce

- [Single-block model](science/model.md) and [science map](science/README.md)
- [Polynomial drift](science/polynomial-drift.md), [moment-counting proof](science/polynomial-moments.md), [affine coding theorem](science/coding.md), [critical crossover](science/crossover.md), and [reversible circuit](science/circuit.md)
- [Watrous bridge](learning/anchor-and-bridge.md) and [30 milestones](learning/milestones.md)
- [Verification](verification/README.md) and [related work](references/RELATED_WORK.md)

```sh
python3 verification/verify_detuning.py
python3 verification/check_rank.py
python3 verification/verify_polynomial.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
