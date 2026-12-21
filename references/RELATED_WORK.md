# Related work

## Phase references and fixed-error coding

Reference-frame-free communication uses invariant sectors to carry quantum information through unknown collective actions. Bartlett, Rudolph and Spekkens study the collective spatial-rotation setting. Zhuang resolves bosonic total-photon-number sectors under a phase held constant over a block, then computes regularized capacities for the resulting channel. Here the phase increment is shared by every slot in one block. At finite error the spread of the index sum inside a fixed-weight sector determines how fine a further restriction is needed. The target is quantum entanglement transmission with every carrier counted. [Bartlett, Rudolph and Spekkens](https://doi.org/10.1103/PhysRevLett.91.027901) · [Zhuang](https://doi.org/10.1103/PhysRevLett.126.060502)

Shao and colleagues recover laser frequency mismatch using announced signal detection results for measurement-device-independent key distribution. That task motivates the frequency-offset model. Here the receiver must return a coherent quantum payload and may use only the counted carriers. The model takes aligned slot labels as supplied. [Shao et al.](https://doi.org/10.1103/PhysRevX.15.021066)

Fixed-resource results for independent qubit dephasing exploit its relation to classical binary symmetric coding. The affine model has a common latent phase and slope. Its joint sectors make the redundancy logarithmic, and the correlated block kernel is evaluated directly. [Tomamichel, Berta and Renes](https://doi.org/10.1038/ncomms11419) · [Renes](https://arxiv.org/abs/1504.05376)

## Ingredients of the proofs

The uniform shell-count estimate in the [coding proof](../science/coding.md) is Theorem 5.5 of Canfield, Janson and Zeilberger specialized to a two-letter inversion count. The converse uses a finite-dimensional form of the transposition bound of Holevo and Werner. The zero-error criterion is the Knill–Laflamme condition applied to the composed encoding and channel. The [critical analysis](../science/crossover.md) evaluates the transposition bound for the Gaussian slope and constructs a trace-preserving encoder attaining it at the stated fidelities. [Canfield, Janson and Zeilberger](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/mahonAug12a.pdf) · [Holevo and Werner](https://arxiv.org/abs/quant-ph/9912067) · [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034)

## Companion research

Quantum Phase Drift Capacity studies the same lossless phase-train interface under Brownian drift and random resets. Those processes have independent phase increments and its capacity uses a long train at fixed noise strength. The affine phase here makes the increments perfectly correlated within a block. The result gives the fixed-error dimension of that block jointly with the detuning scale. [Quantum-Phase-Drift-Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/model-and-blocking.md)

## Higher moments and structured phase noise

The construction of noise-insensitive subspaces for spatially structured phase disturbances is established in distributed metrology. Hamann, Sekatski and Dür distinguish field signals from structured noise by choosing pairs of (approximately) noise-insensitive sensor states, and Wölk, Sekatski and Dür also study higher-dimensional sensing subspaces. Their objective is sensitivity or Bayesian estimation of another spatial field, rather than the maximum reference-preserving quantum communication dimension with every slot counted. We retain the invariant-sector principle. The [polynomial-drift theorem](../science/polynomial-drift.md) instead determines the communication dimension up to uniform constants for the distinct coefficient widths, including arbitrary CPTP encoders and decoders. [Hamann et al.](https://doi.org/10.1088/2058-9565/ac44de) · [Wölk et al.](https://doi.org/10.1088/2058-9565/ab9ba5)

The affine result credits the Mahonian local limit. For higher-degree occupation moments the joint lattice count is not a one-variable inversion statistic. The [moment-counting proof](../science/polynomial-moments.md) uses Fourier inversion and finite differences of binomial polynomials to establish the full local limit and its lattice normalization, including selected subsets of moments. The arbitrary-code transposition and exact-correction arguments remain the inherited quantum-information ingredients. Neither the invariant-sector principle nor use of Fourier inversion is itself the contribution.

The companion [Kerr Phase Query Thresholds](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/7ce356380876cad5fc34028478680ec799166fd7/science/affine_phase_drift.md) uses two fixed occupation moments to isolate a nonlinear sensing phase in a bounded number of bosonic forward calls. It does not determine the large binary-block communication dimension under quadratic drift; the optical estimation theorem retains its own access and photon-budget assumptions. A frequency or chirp coefficient is not a sensed parameter in the coding theorem.

[Structured bibliography](references.bib)
