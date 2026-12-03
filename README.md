# Quantum Detuning Coding

How many qubits can one block carry when the slot timing is known but the relative oscillator phase and frequency are unknown? At fixed error, the frequency offset starts adding to the redundancy when its per-slot scale exceeds $`n^{-3/2}`$.

With $`n`$ counted qubit slots, fixed entanglement infidelity $`\varepsilon`$, and per-slot detuning scale $`n^{-\beta}`$ for $`\beta\ge 0`$, the optimal logical dimension $`M^*`$ satisfies

```math
n-\log_2 M^*=\max\{1/2,2-\beta\}\log_2 n+O_\varepsilon(1).
```

The bound holds for Gaussian detuning and for worst-case detuning bounded by the same scale. It includes schemes that allocate some of the counted slots to pilots. The explicit code uses bit strings of one Hamming weight whose occupied-slot indices have nearly equal sums. Reversible ranking and unranking implement the encoder and decoder with $`O(n^5)`$ elementary gates each, given all-to-all connectivity and hardwired classical counts.

| Detuning regime | Coding consequence |
| --- | --- |
| No offset, or an offset of scale $`n^{-3/2}`$ or smaller at fixed error | Redundancy $`\tfrac12\log_2 n+O_\varepsilon(1)`$ |
| Offset of fixed positive size at fixed error | Redundancy $`2\log_2 n+O_\varepsilon(1)`$ |
| Any positive Gaussian width or bounded offset interval at zero error | The largest joint weight and position-sum sector is optimal |

At the Gaussian scale $`\sigma=a n^{-3/2}`$, the optimal dimension divided by the middle-weight dimension converges to $`\Lambda(a)/\tau`$ for target entanglement fidelity $`0<\tau\le\Lambda(a)`$, where $`\Lambda(a)=2/(1+\sqrt{1+a^2/12})`$. A weighted encoder uses several distinguishable Hamming-weight sectors to reach the converse. The exact constant above that fidelity threshold remains open.

## Sister project

The same two conserved occupation moments cancel affine phase drift in a train of Kerr queries. [Kerr Phase Query Thresholds](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/main/science/affine_phase_drift.md) uses this cancellation to estimate the nonlinear phase with five forward calls. The [Kerr application](science/affine_kerr_application.md) shows how the qubit constraints transfer to the optical experiment.

## Read and reproduce

- [Single-block model](science/model.md) and [science map](science/README.md)
- [Coding theorem](science/coding.md), [critical crossover](science/crossover.md), and [reversible circuit](science/circuit.md)
- [Watrous bridge](learning/anchor-and-bridge.md) and [30 milestones](learning/milestones.md)
- [Verification](verification/README.md) and [related work](references/RELATED_WORK.md)

```sh
python3 verification/verify_detuning.py
python3 verification/check_rank.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
