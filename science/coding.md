# Encoding a single block with unknown detuning

The [polynomial-drift account](polynomial-drift.md) extends the redundancy theorem and arbitrary-code converse to any fixed polynomial degree; this page develops the affine case and its sharper specific counting estimate.

## Model and result

There are $`n`$ qubit slots, with equally spaced, known slot labels $`j=1,\ldots,n`$. The unitary on slot $`j`$ is $`\mathrm{diag}(1,e^{i(\theta+j\omega)})`$. Here $`\theta`$ is an unknown phase in radians and $`\omega`$ is the phase increment in radians per slot. For a physical detuning $`\Delta f`$ in cycles per unit time and slot spacing $`\Delta t`$, $`\omega=2\pi\Delta f\,\Delta t`$. The model describes a fixed detuning within a block, with no loss or other noise.

An encoder maps an $`M`$-dimensional logical input to the $`n`$ carriers. A decoder acts jointly on the received block. Both are arbitrary completely positive trace-preserving maps and may use local ancillas. There is no preshared entanglement, external phase reference, side channel, or feedback to the sender during the block. Every carrier is counted, including any carrier the encoder assigns to a pilot. The phases are independent of the input. To define the fidelity, prepare a maximally entangled state $`\Phi_M`$ on the logical input and an untouched reference. The entanglement transmission fidelity is the overlap of the final reference and logical output state with $`\Phi_M`$.

We consider two criteria. The Gaussian criterion averages fidelity over a uniform $`\theta`$ and an independent Gaussian $`\omega`$ with mean zero and standard deviation $`\sigma`$. The bounded criterion requires fidelity uniformly over all $`\theta`$ and all $`|\omega|\le \sigma`$. Let $`M^{\mathrm G}_\varepsilon(n,\sigma)`$ and $`M^{\mathrm B}_\varepsilon(n,\sigma)`$ denote the largest dimensions at fidelity at least $`1-\varepsilon`$ under these criteria.

**Theorem.** Fix $`0\lt \varepsilon\lt 1`$. For either criterion and every $`\sigma\ge0`$,
```math
M^{\mathrm G}_\varepsilon(n,\sigma),\ M^{\mathrm B}_\varepsilon(n,\sigma)
=
\Theta_\varepsilon\!\left(
\frac{2^n}{n^2}\min\{n^{3/2},\,1+\sigma^{-1}\}
\right),
```
where $`1+\sigma^{-1}=+\infty`$ at $`\sigma=0`$. The comparison constants are independent of $`\sigma`$ and $`n`$. In particular, with $`\sigma=n^{-\beta}`$ and $`\beta\ge0`$,
```math
n-\log_2 M_\varepsilon(n,\sigma)
=
\max\{1/2,\,2-\beta\}\log_2 n+O_\varepsilon(1).
```
The construction meets the same fidelity guarantee for every logical input purified by an arbitrary reference. The converse needs only the maximally entangled test.

At zero error, any $`\sigma\gt 0`$ gives
```math
M^{\mathrm G}_0(n,\sigma)=M^{\mathrm B}_0(n,\sigma)
=\max_{w,s} d_{w,s}
\sim \frac{4\sqrt 3}{\pi}\frac{2^n}{n^2},
```
where $`d_{w,s}`$ counts the binary strings with exactly $`w`$ ones and sum $`s`$ of their occupied positions. At $`\sigma=0`$ the exact optimum is $`\binom{n}{\lfloor n/2\rfloor}`$. These are one-block statements. In particular, the fixed-error theorem uses the prescribed $`\sigma`$ at each $`n`$.

## Counting strings of fixed weight and position sum

For a binary string $`x`$ put $`W(x)=\sum_j x_j`$ and $`S(x)=\sum_j jx_j`$. The phase of $`|x\rangle`$ is $`\theta W(x)+\omega S(x)`$. Write
```math
d_{w,s}=\#\{x: W(x)=w,\ S(x)=s\},\qquad d_w=\binom{n}{w}.
```
If $`W=w`$, the occupied slots form a uniformly sampled $`w`$-subset of $`\{1,\ldots,n\}`$. Its position sum has mean $`\mu_w=w(n+1)/2`$ and variance $`V_w=w(n-w)(n+1)/12`$. If the occupied positions are $`j_1\lt \cdots\lt j_w`$, then $`\sum_i(j_i-i)`$ counts zeros preceding ones, a two-letter inversion statistic after choosing the appropriate order for the letters. It is $`S-w(w+1)/2`$. The local limit theorem for the Mahonian distribution on words gives, uniformly for $`n/3\le w\le 2n/3`$ and integer $`s`$,
```math
\frac{d_{w,s}}{d_w}
=
\frac{1}{\sqrt{2\pi V_w}}
\left[\exp\!\left(-\frac{(s-\mu_w)^2}{2V_w}\right)
+O(n^{-1})\right].
```
This is the binary specialization of Canfield, Janson, and Zeilberger, Theorem 5.5. [Primary paper](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/mahonAug12a.pdf)

Two consequences will be used. For all $`w,s`$, $`d_{w,s}\le C2^n n^{-2}`$. In the central range, this follows from the local limit theorem and $`\max_w d_w=O(2^n n^{-1/2})`$. Outside the central range the binomial tail gives $`d_{w,s}\le d_w\le 2^n e^{-cn}`$. At $`w=\lfloor n/2\rfloor`$ every integer $`s`$ in $`|s-\mu_w|\le c_0n^{3/2}`$ has $`d_{w,s}\ge c_1 2^n n^{-2}`$ for any fixed $`c_0\gt 0`$ and sufficiently large $`n`$, with $`c_1\gt 0`$ depending on $`c_0`$.

The same estimates give the largest joint sector to leading order. Weights with $`|w-n/2|\gt n^{2/3}`$ contribute at most $`2^n e^{-c n^{1/3}}`$. Inside this window, $`V_w\sim n^3/48`$ uniformly and $`d_w\le \binom{n}{\lfloor n/2\rfloor}`$. The local limit upper bound follows by replacing its exponential by one. Take $`w=\lfloor n/2\rfloor`$ and $`s`$ a nearest integer to $`\mu_w`$ for the matching lower bound. Multiplying the central binomial asymptotic by $`(2\pi n^3/48)^{-1/2}`$ gives the displayed constant.

## The code

Set $`w=\lfloor n/2\rfloor`$. Take consecutive integer position sums centered as closely as possible on $`\mu_w`$. Choose their number to be
```math
L=\max\left\{1,\left\lfloor \min\{c_0 n^{3/2},\,1+\sqrt{2\varepsilon}/\sigma\}\right\rfloor\right\},
```
with a fixed sufficiently small $`c_0\gt 0`$ and the usual infinite-width convention at $`\sigma=0`$. Use every weight-$`w`$ binary word in that interval. Encode by mapping distinct logical basis states to the corresponding words. The channel preserves their span. Decode with the inverse isometry on this span, extended to a trace-preserving map on all received states. Arbitrary powers of two can be accommodated by retaining an initial segment of the word list, at most halving its dimension when converting the result to a whole number of logical qubits.

The common phase acts as a scalar on all codewords. For any two of them, $`|S(x)-S(y)|\le L-1`$. If $`\sigma\gt 0`$, the choice of $`L`$ ensures $`\sigma|S(x)-S(y)|\le\sqrt{2\varepsilon}`$. Under the bounded criterion, the real part of the coherence factor $`e^{i\omega(S(x)-S(y))}`$ is at least $`1-\varepsilon`$ by $`\cos t\ge1-t^2/2`$. Averaging over a mean-zero Gaussian of variance $`\sigma^2`$ gives the same estimate from the cosine inequality. For $`\sigma=0`$ every factor is one.

For any purified logical input let $`p_x`$ be its populations in the codeword basis. The entanglement fidelity after reversing the encoding is the sum of the coherence factors weighted by $`p_{x}p_{y}`$. Because the real parts are at least $`1-\varepsilon`$, the fidelity is at least $`1-\varepsilon`$. The central shell estimate and the definition of $`L`$ now give the lower bound uniformly in $`\sigma`$. The case of finitely many small $`n`$ can be absorbed into the comparison constants.

The basis map has a concrete reversible implementation. Count the admissible completions after each prefix using a table indexed by the slot number, current weight, and current position sum. The entry is the sum of the entries for appending zero or one. With the prescribed interval as a terminal condition, lexicographic unranking selects each bit by comparing the logical index with the number of completions whose next bit is zero. Reversible ranking computes the inverse. The table has $`O(n^4)`$ entries of $`O(n)`$ bits and can be compiled into ordinary reversible lookup gates. Reversible computation and uncomputation clear the index and temporary registers in the forward encoding. This establishes a polynomial-size implementation without assuming QRAM. The fidelity proof applies directly to the encoded words.

## A converse for every encoder and decoder

For a Schur channel $`\mathcal N`$ with $`\mathcal N(|x\rangle\langle y|)=G_{xy}|x\rangle\langle y|`$, let $`A`$ be the matrix with entries $`|G_{xy}|`$. For any pure reference and channel-input state written as $`\sum_x v_x\otimes |x\rangle`$, the partial transpose over the reference after transmission has trace norm at most
```math
\sum_{x,y}|G_{xy}|\,\|v_x\|\,\|v_y\|
\le \lambda_{\max}(A).
```
The first step is the triangle inequality on the expansion into tensor products of rank-one matrices. A factor $`|v_x\rangle\langle v_y|`$ has trace norm $`\|v_x\|\|v_y\|`$, which transposition preserves. The second step is the Rayleigh bound for the real symmetric $`A`$, since $`\sum_x\|v_x\|^2=1`$. By convexity the estimate applies to mixed states, including the output of any encoder. A trace-preserving completely positive decoder acts on the other tensor factor and contracts the trace norm of Hermitian operators, so it preserves this upper bound. The maximal entanglement test then gives
```math
F_{\rm e}
=\mathrm{tr}\bigl(\Phi_M^{T_R}\rho^{T_R}\bigr)
\le \|\Phi_M^{T_R}\|_\infty\,\|\rho^{T_R}\|_1
\le \frac{\lambda_{\max}(A)}{M}.
```
Here $`\rho`$ is the final reference and output state and $`\Phi_M^{T_R}`$ is the swap divided by $`M`$. The inequality is an evaluation of the transposition approach for Schur channels. [Holevo and Werner](https://arxiv.org/abs/quant-ph/9912067)

For the Gaussian model, the uniform common phase resolves the charge blocks and
```math
G_{xy}=\boldsymbol 1_{\{W(x)=W(y)\}}
        \exp[-\sigma^2(S(x)-S(y))^2/2].
```
This is entrywise nonnegative. Any row of $`G`$ is bounded in sum by $`d_{W(x)}`$ since its entries are at most one. If $`\sigma\gt 0`$, the uniform bound on $`d_{w,s}`$ gives a second estimate,
```math
\sum_y G_{xy}
\le C 2^n n^{-2}\sum_{r\in\mathbb Z}e^{-\sigma^2r^2/2}
\le C' 2^n n^{-2}(1+\sigma^{-1}),
```
where the last inequality follows by comparing the positive-index sum with a Gaussian integral. The maximum row sum bounds $`\lambda_{\max}(G)`$. Combining both row estimates and dividing by $`1-\varepsilon`$ gives the claimed converse.

A code that works uniformly in the bounded model also succeeds on each probability mixture supported within that model, because overlap with $`\Phi_M`$ is linear in the decoded state. For $`\sigma\gt 0`$ use a uniform common phase and draw $`\omega`$ as the sum of two independent uniforms on $`[-\sigma/2,\sigma/2]`$. This is supported in $`[-\sigma,\sigma]`$ and gives the nonnegative Gram entries
```math
G_{xy}=\boldsymbol 1_{\{W(x)=W(y)\}}
       \mathrm{sinc}^2\!\bigl(\sigma(S(x)-S(y))/2\bigr),
\qquad \mathrm{sinc}(t)=\frac{\sin t}{t}
```
with $`\mathrm{sinc}(0)=1`$. Its integer row sum over the position differences is $`O(1+\sigma^{-1})`$, by summing the bound $`\min\{1,4/(\sigma r)^2\}`$ for $`r\ne0`$. The same two row bounds apply. At $`\sigma=0`$ the uniform common phase leaves the Hamming-weight blocks and the $`d_w`$ bound suffices.

## Zero error

Let $`P_{w,s}`$ project onto the joint eigenspace with $`W=w`$ and $`S=s`$. For positive $`\sigma`$, the Gaussian mixture has a Kraus span equal to $`\mathrm{span}\{P_{w,s}\}`$. One way to see this is to group the distinct phase factors by $`(w,s)`$. The finite Gram matrix of the functions $`e^{i(w\theta+s\omega)}`$ is positive definite: different weights are orthogonal under the common phase average, and for each weight a nonzero trigonometric polynomial in $`\omega`$ cannot vanish on an interval. The Gaussian slope has positive density on intervals. The same argument applies to the compactly supported triangular slope mixture used in the bounded converse.

Write the encoder's Kraus operators as $`E_a`$. If the composition of the encoder and the channel is exactly reversible on the logical space, Knill–Laflamme applies to it. Its Kraus span includes every $`P_{w,s}E_a`$. In particular,
```math
E_a^\dagger P_{w,s}E_a=c_{a,w,s} I_M,\qquad c_{a,w,s}\ge 0.
```
At least one $`c_{a,w,s}`$ is positive, since these positive operators sum to $`I_M`$. For that term $`P_{w,s}E_a`$ has rank $`M`$, bounded by the rank of $`P_{w,s}`$. A fidelity of one on $`\Phi_M`$ implies exact reversibility, since it fixes the Choi state of the composed map. In the bounded model a uniform zero-error code must succeed on the triangular mixture, so the same necessary condition follows. For either model, the largest joint sector attains the bound since the phase is constant throughout that sector. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034)

At $`\sigma=0`$, replace the joint projectors by the Hamming-weight projectors. Uniform averaging of the common phase spans these projectors, and the largest weight sector attains the converse.

## Interpretation

The typical spread of $`S`$ within the middle weight is of order $`n^{3/2}`$. A phase increment of size $`n^{-3/2}`$ is therefore sufficient to preserve the coefficient of the common-phase redundancy at fixed error. Above that scale, narrowing the range of position sums adds a term to the redundancy that no encoder or decoder can remove in this model. At zero error, every nonzero range of admissible detunings caps the dimension at the largest joint sector, and an encoding entirely within that sector attains it.

The result uses lossless carriers, known slot timing, and an unknown phase that is affine across a single block. The independent-increment Brownian and reset models use a phase process with a different correlation structure and study a long-train coding limit. Constant-phase reference-free bosonic communication supplies the common-phase sector premise. The present position-sum constraint and finite-block scaling arise from the within-block detuning. [Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/model-and-blocking.md) · [Zhuang](https://doi.org/10.1103/PhysRevLett.126.060502)
