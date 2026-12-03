# Affine drift in Kerr phase estimation

In the [qubit coding model](model.md), a bit string acquires the phase $`\theta W(x)+\omega S(x)`$. Equal Hamming weights $`W(x)`$ and equal position sums $`S(x)`$ protect a superposition against both unknown phases. The same constraints can be imposed on photon occupations in a sequence of known query slots.

## Occupation moments

On slot $`j`$, a forward Kerr query applied to a number state $`|n_j\rangle`$ contributes the phase factor $`e^{-i[\vartheta\binom{n_j}{2}+(\beta+j\omega)n_j]}`$. Across a tuple of occupancies, define

```math
S=\sum_j n_j,\qquad P=\sum_j jn_j,\qquad g=\sum_j\binom{n_j}{2}.
```

The total $`S`$ and the time moment $`P`$ play the roles of the Hamming weight and position sum. Holding them fixed makes the nuisance factor $`e^{-i(\beta S+\omega P)}`$ the same across all branches. Varying $`g`$ within that sector leaves a relative phase that carries information about the Kerr angle $`\vartheta`$.

For example, the five-slot tuples $`(1,1,2,1,1)`$ and $`(1,2,0,2,1)`$ both have $`S=6`$ and $`P=18`$. Their Kerr frequencies are one and two, so the second amplitude picks up the relative factor $`e^{-i\vartheta}`$. A large consecutive band of such frequencies gives increasingly precise global estimates.

## What the transfer gives

[Kerr Phase Query Thresholds](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/main/science/affine_phase_drift.md) proves the five-call threshold. With at most four calls, the modular obstruction in each joint-moment sector prevents consistency for any fixed absolutely continuous joint phase prior. With five calls, the sector $`S=5L+1`$, $`P=3S`$ supports a band of quadratic length in the photon cap $`N`$. Charged number-state preparation, five complete forward calls and finite Fourier readout give pointwise $`O(N^{-4})`$ sine risk and $`O(N^{-2})`$ wrapped RMS error. Preparation and unloading use known number-selective controls, and the optical probe uses a fixed total with zero external reference photons. The sister account gives the arithmetic proof, control model and finite verification.
