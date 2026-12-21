# Watrous bridge to quantum detuning coding

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The [author's chapter index](https://cs.uwaterloo.ca/~watrous/TQI/) links to the publicly readable author manuscript. The section numbers below refer to that manuscript.

| Read | Use here |
| --- | --- |
| §2.2.2, [representations of channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Describe a block as a mixture of diagonal unitaries. Use Kraus representations to include irreversible encoding and decoding. |
| §3.2 and §3.3.2, [fidelity and trace norm](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Test a decoded logical state together with its reference. Apply trace-norm contraction after decoding, as in Corollary 3.40. |
| §4.1.3, [Schur channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Represent the noise by a matrix that multiplies each pair of computational-basis strings entry by entry. |
| §8.2, [quantum information over quantum channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf) | Identify the roles of the encoder, noisy channel and decoder. Here the channel is an entire train of correlated slots, with a fixed fidelity target for that train. |

## From a phase on one slot to a channel on a block

Think of a sender and receiver who agree on which qubit arrived in each slot. Their relative oscillator phase starts at an unknown angle $`\theta`$ and advances by an unknown angle $`\omega`$ per slot. In slot $`j`$, the state $`|1\rangle`$ acquires phase $`\theta+j\omega`$ relative to $`|0\rangle`$.

For a basis string $`x`$, write $`W(x)`$ for its number of ones and $`S(x)`$ for the sum of their slot indices. The total phase is $`\theta W(x)+\omega S(x)`$. This gives two simple rules for preserving a superposition. Equal weights remove the common phase exactly. Equal position sums also remove the frequency offset exactly. A band of nearby position sums admits more strings and preserves their relative phases approximately.

For a uniform common phase and an independent mean-zero Gaussian offset of standard deviation $`\sigma`$, the entire block channel has the Schur form from §4.1.3. Its entry indexed by $`x,y`$ vanishes when their weights differ. When their weights agree, the entry is

```math
G_{xy}=\exp\!\left[-\frac{\sigma^2}{2}\bigl(S(x)-S(y)\bigr)^2\right].
```

The matrix entry describes the survival of the coherence between these two strings. Every diagonal entry is one, so counting the transmitted basis strings alone would miss the loss of coherence. [Channel model](../science/model.md)

## Four slots, one logical qubit

In four slots, the strings $`|1001\rangle`$ and $`|0110\rangle`$ each have weight two and position sum five. Encode the logical basis into this pair. The channel multiplies both codewords by the same phase for every $`\theta`$ and $`\omega`$. Relative amplitudes are preserved, including those in a state entangled with a reference. Inverting the encoding delivers the logical qubit.

Replace the second word with $`|1010\rangle`$, whose position sum is four. The weight remains fixed and the position sums differ by one. Now the logical off-diagonal is multiplied by $`g=\exp(-\sigma^2/2)`$, and the overlap with a maximally entangled logical-reference state after decoding is $`(1+g)/2`$. Watrous's fidelity to that pure target is the square root of this overlap. The project uses the overlap itself as entanglement fidelity, with infidelity one minus the overlap. [Coding theorem](../science/coding.md)

## Why the theorem needs both counting and a converse

Around the middle weight, there are of order $`2^n/\sqrt n`$ strings. Their position sums spread over order $`n^{3/2}`$ integer values. A narrow band keeps the phase differences small and its population gives the number of logical basis states the encoder can use. The [rank and unrank circuit](../science/circuit.md) turns the list of allowed strings into a coherent map without measuring the logical input.

A code can use encodings far more general than selecting basis strings. The converse starts from an arbitrary encoded state kept with a reference and bounds the trace norm after partial transpose of that reference. The transpose commutes with all decoding on the received system. Trace-norm contraction and the partial transpose of the maximally entangled target then bound the fidelity of every decoder. The [coding proof](../science/coding.md) connects this quantity to the Schur matrix; the [critical regime](../science/crossover.md) evaluates its Gaussian-kernel limit.

The manuscript supplies the channel, fidelity and norm vocabulary. The research account develops the weighted-string counting, the exact-correction argument, the arbitrary-code converse for this channel and the finite-block asymptotics. Continue through the [milestone map](milestones.md).

## From exact cancellation to estimation

Replace the binary slot labels by nonnegative photon occupations. Fix their total and time moment as in the four-slot qubit example. The affine nuisance phase remains common to every branch, while a nonlinear Kerr term supplies an observable relative phase. In Watrous §2.3.1 the resulting measurement gives a classical outcome, and §3.1.2 provides the discrimination language for a converse on global estimates. Use the two explicit Fock tuples in the [Kerr application](../science/affine_kerr_application.md) to compute the common nuisance phase and the relative Kerr phase.

## From affine phase to chirp

The phase can also contain $`\omega_2\binom{i}{2}`$ at slot $`i`$. Consider the eight-slot words `10010110` and `01101001`. Their occupied positions are respectively $`\{1,4,6,7\}`$ and $`\{2,3,5,8\}`$. Both have weight four, position sum eighteen and quadratic binomial moment forty-two. Consequently their span preserves a reference-entangled qubit exactly even with an arbitrary common phase, frequency offset and chirp.

For a large block, $`T_j=\sum_i\binom{i}{j}x_i`$ has standard deviation of order $`n^{j+1/2}`$ under uniform words. A band containing many neighboring moment values trades dimension for phase error. The new [polynomial coding theorem](../science/polynomial-drift.md) proves that the tradeoff is optimal in order. The [lattice counting proof](../science/polynomial-moments.md) explains why broad concentration alone would not be enough for the converse: bounding the number of words of every exact charge vector requires controlling Fourier peaks. Watrous §2.2.2 and §4.1.3 supply the channel representation, and §3.3.2 supplies the same norm contraction used in the arbitrary-code proof.
