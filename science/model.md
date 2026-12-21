# The single-block phase model

One qubit passes through each of $`n`$ known, equally spaced slots. The transmitted computational basis bit in slot $`j`$ acquires a relative phase $`\theta+j\omega`$ on its excited level. The offset $`\omega`$ is in radians per slot, equal to $`2\pi\Delta f\,\Delta t`$ for frequency difference $`\Delta f`$ in cycles per unit time and slot spacing $`\Delta t`$. The unknown phase and frequency are constant parameters of this block. Slot labels are already aligned.

A string $`x`$ has Hamming weight $`W(x)`$ and index sum $`S(x)`$. The block unitary acts as

```math
U_{\theta,\omega}|x\rangle
=\exp\!\left[i\bigl(\theta W(x)+\omega S(x)\bigr)\right]|x\rangle,
\quad W(x)=\sum_{j=1}^n x_j,\quad S(x)=\sum_{j=1}^n jx_j.
```

The source and receiver can act jointly on their own local registers. An encoder takes an arbitrary logical input, and a decoder returns a state of the same dimension. All $`n`$ transmitted slots count, including any pilot slots used by either coding scheme. The parties have neither preshared entanglement nor a separate channel, external phase information or in-flight feedback. This model contains dephasing only. It assumes identified slots and excludes loss, mode distortion and additional phase fluctuations.

## Two noise criteria

The Gaussian criterion averages entanglement fidelity over uniform $`\theta`$ and independent zero-mean Gaussian $`\omega`$ with standard deviation $`\sigma`$. The bounded criterion asks for the guarantee at every $`\theta`$ and $`|\omega|\le\sigma`$. Encoders and decoders can know the law or bound.

To test an $`M`$-dimensional code, prepare the logical register maximally entangled with an untouched reference. The fidelity is the overlap of the decoded joint state with that same pure state. The code dimension is counted at a fixed target overlap $`1-\varepsilon`$ for that one block. The reversible band code also guarantees this overlap for every purified logical input. The weighted critical-window construction uses the maximally entangled criterion.

## A four-slot code

The strings `1001` and `0110` have the same Hamming weight and position sum. Both acquire the same phase, so their two-dimensional span carries one logical qubit at zero error. For the pair `1001` and `1010` the weights agree and the position sums differ by one. Under Gaussian detuning, the coherence is multiplied by $`e^{-\sigma^2/2}`$, giving fidelity $`(1+e^{-\sigma^2/2})/2`$ for this two-dimensional code.

The [coding theorem](coding.md) generalizes this distinction to all block lengths. The [critical regime](crossover.md) concerns one block while the detuning law scales with its length.

## Beyond a constant frequency

The [polynomial phase model](polynomial-drift.md) allows a frequency that changes across the slots and higher finite differences of phase. It keeps the same communication and fidelity conventions, but uses the additional occupation moments of the slot indices. The affine model in this page remains the degree-one case.
