# Coding against polynomial phase drift

During a single block, the oscillator frequency need not remain constant. A quadratic phase across the slots has a constant frequency increment between adjacent slots (a chirp). Higher finite differences describe further deterministic variation within the block. The occupation moments controlling the accumulated phase have different natural widths, so the corresponding coefficients cannot share one calibration threshold.

## Model and theorem

Fix an integer degree $`q\ge0`$, independently of the block length $`n`$. The phase in labeled slot $`i`$ is

```math
\theta_i=\theta+\sum_{j=1}^q\omega_j\binom{i}{j},
\qquad i=1,\ldots,n.
```

The binomial basis makes the Newton coefficients explicit: $`\omega_j`$ is the order-$`j`$ initial forward difference (at virtual slot zero), and $`\omega_q`$ is the constant highest difference. In particular $`q=1`$ is the [affine model](model.md) and $`q=2`$ adds a chirp $`\omega_2`$. For a bit string $`x`$, let $`T_j(x)=\sum_i\binom{i}{j}x_i`$. The block unitary acts as

```math
U|x\rangle=\exp\left[i\left(\theta T_0(x)+
\sum_{j=1}^q\omega_jT_j(x)\right)\right]|x\rangle.
```

The encoders and decoders are arbitrary local CPTP maps, with all $`n`$ carriers counted, including pilots. No external phase information, preshared entanglement, extra channel or feedback is supplied. The carriers are lossless and the slot labels are aligned, as in the [original model](model.md).

For the Gaussian criterion, $`\theta`$ is uniform on the circle and the $`\omega_j`$ are independent centered real Gaussians with standard deviations $`\sigma_j\ge0`$, independent of $`\theta`$. A zero width means a deterministic zero coefficient. The bounded criterion instead requires success for every $`\theta`$ and coefficient vector with $`|\omega_j|\le\sigma_j`$. The success criterion in both cases is the overlap with the maximally entangled logical input and its untouched reference after decoding, with error at most $`\varepsilon`$.

**Theorem.** For fixed $`q`$ and $`0\lt\varepsilon\lt1`$, the largest logical dimension for either criterion obeys

```math
M_\varepsilon(n;\boldsymbol\sigma)
=\Theta_{q,\varepsilon}\!\left(
\frac{2^n}{\sqrt n}
\prod_{j=1}^q\min\left\{1,\frac{1+\sigma_j^{-1}}{n^{j+1/2}}\right\}
\right).
```

At zero width the inverse is interpreted as infinity. The comparison constants are uniform in $`n`$ and all widths, which can depend on $`n`$. The lower bound is a basis-isometry code guaranteeing the target overlap for every purified logical input. The converse covers arbitrary encoding and decoding using the maximally entangled test.

For $`\sigma_j=n^{-\beta_j}`$ with nonnegative exponents, the redundancy is therefore

```math
n-\log_2 M_\varepsilon
=\left[\frac12+\sum_{j=1}^q\max\{0,j+1/2-\beta_j\}\right]\log_2 n
+O_{q,\varepsilon}(1).
```

The additional chirp threshold is $`n^{-5/2}`$, distinct from the affine threshold $`n^{-3/2}`$. When both the frequency offset and chirp have constant positive widths, the redundancy is $`\frac92\log_2n+O_\varepsilon(1)`$. If only a chirp is uncertain, the coefficient becomes $`3`$ rather than $`9/2`$.

## A simultaneous moment-band code

For a uniformly distributed bit string, the variance of $`T_j`$ is $`\frac14\sum_i\binom{i}{j}^2=O_q(n^{2j+1})`$. Choose a sufficiently large fixed constant $`K_q`$ so that, by Chebyshev's inequality and a union bound over the $`q+1`$ moments, at least half of all strings lie in the central box of radii $`K_q n^{j+1/2}`$ around the respective means.

Partition the central weight range into its individual integer weights. For each other coordinate, partition its integer values into intervals of at most

```math
L_j=\max\left\{1,\left\lfloor
\min\left\{n^{j+1/2},1+\frac{\sqrt{2\varepsilon}}{q\sigma_j}\right\}
\right\rfloor\right\}
```

consecutive integers for $`q\ge1`$, again with the infinity convention. When $`q=0`$ only the weight partition is needed. The number of boxes is at most a constant (depending on $`q,\varepsilon`$) times

```math
\sqrt n\prod_{j=1}^q\max\left\{1,
\frac{n^{j+1/2}}{1+\sigma_j^{-1}}\right\}.
```

One box contains at least the target number of strings up to a fixed factor because the central box contains at least $`2^{n-1}`$ strings. Encode the logical basis into those words. Within that set the weight is fixed and the difference in moment $`j`$ is at most $`L_j-1`$. Under the deterministic coefficient constraint, across any two codewords the magnitude of the relative phase from the uncertain terms is at most

```math
\sum_{j=1}^q\sigma_j(L_j-1)\le\sqrt{2\varepsilon}.
```

Terms with zero width contribute zero. The real part of every coherence multiplier is at least $`1-\varepsilon`$ by the cosine inequality. For independent centered Gaussian coefficients, the variance of the same phase is at most $`\sum_j\sigma_j^2(L_j-1)^2\le2\varepsilon`$, and the average coherence has the same lower bound. The channel preserves the coded span, and the inverse basis isometry is a decoder on it. For any purified logical state the decoded overlap is the sum of the coherence multipliers weighted by the logical basis probabilities in pairs. Those nonnegative pair weights sum to one, establishing the claimed stronger fidelity guarantee.

### Implementing the band

Select one suitable box by counting basis words, then use lexicographic rank and unrank with a dynamic-programming table extending the [affine circuit](circuit.md). At prefix length $`i`$, the residual count is the number of suffixes that bring the accumulated moment vector into the chosen box. The recursion sums the two counts from appending zero or one. Appending one changes the vector by $`(\binom{i+1}{j})_{j=0}^q`$. Terminal values are one inside the selected box and zero elsewhere.

There are $`n+1`$ prefix layers, and moment $`j`$ ranges over $`O_q(n^{j+1})`$ integer values, so the table has $`O_q(n^{1+(q+1)(q+2)/2})`$ entries, each containing at most $`n+1`$ bits. This also bounds the size of a classical table of all joint counts, which permits classical selection of a largest candidate box. In the quantum circuit the per-layer completion counts can be hardwired into reversible comparisons of the moment register with each stored address and controlled XORs of its stored count. Scanning all such layers at successive prefix steps costs at most a polynomial in $`n`$ for each fixed $`q`$; no coherent random-access memory is assumed. Compare the rank with the zero-child count, choose the next bit and update the rank; the reverse calculation ranks the chosen word. Computing and reversing the rank calculation clears work registers as in the affine construction. Converting to whole qubits can cost at most a factor of two in dimension. This gives an exact ideal-gate basis map and polynomial-size arithmetic, not a bound uniform in growing $`q`$ or a claim of low physical gate cost.

## Converse with arbitrary encoding and decoding

The averaged channel has Schur matrix $`G`$. For the Gaussian law,

```math
G_{xy}=\boldsymbol 1_{T_0(x)=T_0(y)}
\prod_{j=1}^q
\exp\left[-\sigma_j^2(T_j(x)-T_j(y))^2/2\right].
```

The [transposition argument](coding.md#a-converse-for-every-encoder-and-decoder) bounds the maximally entangled overlap of any encoded and decoded channel by $`\lambda_{\max}(|G|)/M`$, where the matrix absolute value here is entrywise. It therefore suffices to bound the largest row sum.

For each width write $`a_j=1+\sigma_j^{-1}`$ (infinite if zero), and select the active indices

```math
J=\{0\}\cup\{j\ge1:a_j\le n^{j+1/2}\}.
```

Ignore the factors at inactive indices, since they are bounded above by one. For the remaining moment vector, the [uniform point count](polynomial-moments.md) gives at most $`C_q2^n n^{-D_J}`$ words with any specified values, where $`D_J=\sum_{j\in J}(j+1/2)`$. Sum over the integer differences in the active coordinates, with the weight fixed. The Gaussian kernel has integer sum $`O(1+\sigma_j^{-1})=O(a_j)`$ in each such coordinate. Uniformly for every row,

```math
\sum_yG_{xy}\le C_q\,\frac{2^n}{\sqrt n}
\prod_{j\in J\setminus\{0\}}\frac{a_j}{n^{j+1/2}}.
```

This is the product in the theorem because every omitted factor has its minimum equal to one. Divide by the required overlap $`1-\varepsilon`$ to bound the logical dimension.

A bounded-criterion code must also succeed on every random mixture supported by the promise, including uniform $`\theta`$ and independent triangular coefficient variables obtained by adding two uniforms on $`[-\sigma_j/2,\sigma_j/2]`$. Its Schur matrix has the same weight restriction and replaces each exponential by

```math
\mathrm{sinc}^2\left(\frac{\sigma_j}{2}(T_j(x)-T_j(y))\right),
\qquad \mathrm{sinc}(z)=\frac{\sin z}{z},\quad \mathrm{sinc}(0)=1.
```

This nonnegative kernel has integer sum $`O(1+\sigma_j^{-1})`$, by the bound $`\min\{1,4/(\sigma_j r)^2\}`$ at nonzero integer $`r`$. The identical row-sum argument applies. The code lower bound and the converse together are uniform in all widths.

## Zero error and the exact leading constant

Let $`J_+=\{0\}\cup\{j\ge1:\sigma_j>0\}`$. For either criterion the optimal exact code dimension is

```math
M_0(n;\boldsymbol\sigma)=\max_s d_{J_+}(s).
```

A fixed sector attains this bound. The converse follows exactly as in the [affine zero-error argument](coding.md#zero-error): for the Gaussian law or the triangular mixture the Kraus span contains every joint moment-sector projector $`P_s`$. To see this, a nonzero finite trigonometric polynomial in the active coefficients cannot vanish on an open product of intervals; apply the one-variable identity successively in each coordinate. Uniform common-phase averaging makes distinct weights orthogonal. Thus the finite coefficient Gram matrix for distinct moment labels is positive definite on their span. If $`E_a`$ are the encoder Kraus operators, exact reversibility implies $`E_a^\dagger P_s E_a=c_{a,s}I_M`$ by Knill–Laflamme; some coefficient is positive by trace preservation. That term requires a sector of rank at least $`M`$, whatever the decoder does. This shows why arbitrarily small but positive coefficient uncertainty matters at zero error.

The moment-counting local limit supplies the leading constant for each possible active set,

```math
M_0\sim
\frac{2^n n^{-D_{J_+}}}{(2\pi)^{|J_+|/2}\sqrt{\det\Sigma_{J_+}}}.
```

For a nonzero frequency interval and nonzero chirp interval,

```math
M_0\sim\frac{192\sqrt{15}}{(2\pi)^{3/2}}\frac{2^n}{n^{9/2}}.
```

The Gaussian and bounded claims are distinct guarantees. The Gaussian result assumes independent Newton coefficients; a general correlated Gaussian covariance, nonpolynomial phase trajectory, slot jitter and losses are outside this theorem. The bounded result covers every coefficient vector in the rectangular promise, regardless of how such a vector is chosen independently of the transmitted state. The exact [critical Gaussian crossover](crossover.md) is retained for affine drift only; the polynomial theorem gives fixed-error dimensions up to constants and the exact leading zero-error dimension.
