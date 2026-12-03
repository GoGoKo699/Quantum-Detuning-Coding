# Quantum Detuning Coding

How much quantum information can a train of qubits carry when its slots are aligned but its phase changes by an unknown constant increment per slot?

For $`n`$ counted slots and a slope of size $`n^{-\beta}`$, the coefficient of $`\log_2 n`$ in the optimal fixed-error redundancy is $`\max\{1/2,2-\beta\}`$.

```math
\log_2 M^*=n-\max\{1/2,2-\beta\}\log_2 n+O_\varepsilon(1).
```

| Slope scale | Redundancy |
| --- | --- |
| $`n^{-3/2}`$ or smaller | $`\tfrac12\log_2 n+O_\varepsilon(1)`$ |
