# The critical detuning scale

Fix Gaussian per-slot detuning standard deviation $`\sigma_n=a n^{-3/2}`$ with $`a\geq 0`$. Let $`D_n=\binom n{\lfloor n/2\rfloor}`$ and let $`M_n^*(\tau)`$ be the maximum logical dimension at maximally entangled transmission fidelity at least $`\tau\in(0,1)`$. This section uses the Gaussian noise law throughout. The rate statements concern a single $`n`$-slot block.

Write

```math
\Lambda(a)=\frac{2}{1+\sqrt{1+a^2/12}}.
```

The transposition converse gives

```math
\limsup_{n\to\infty}\frac{M_n^*(\tau)}{D_n}\leq\frac{\Lambda(a)}{\tau}.
```

For $`0\lt \tau\leq\Lambda(a)`$ the limit exists and equality holds. The encoder uses the Hamming weight of the transmitted block to identify which compression branch occurred. At $`\tau\gt \Lambda(a)`$ a truncated version yields explicit lower bounds.

## Computing the spectral converse

For each weight $`k`$, set $`d_{n,k}=\binom nk`$. On a uniformly sampled weight-$`k`$ string define the centered scaled position sum

```math
X_{n,k}=\frac{S-k(n+1)/2}{n^{3/2}},\qquad \mu_{n,k}=\mathcal L(X_{n,k}).
```

The channel Gram matrix vanishes between different weights. The weight-$`k`$ block has entries $`K_a(X_i,X_j)`$ for $`K_a(x,y)=\exp[-a^2(x-y)^2/2]`$. Its nonzero eigenvalues, divided by $`d_{n,k}`$, are the nonzero eigenvalues of the integral operator $`T_{n,k}`$ with kernel $`K_a`$ on $`L^2(\mu_{n,k})`$. To see this, group strings of equal position sum and identify constant vectors on each group with functions on the empirical measure. The matrix vanishes on groupwise zero-sum vectors.

Along every sequence $`|k-n/2|\leq R\sqrt n`$ for fixed $`R`$, the fixed-weight sum local limit theorem gives $`\mu_{n,k}\Rightarrow\mu=N(0,v)`$, where $`v=1/48`$. In fact the conditional variance before scaling is $`k(n-k)(n+1)/12`$. The uniform local estimate integrates to weak convergence by a Riemann sum on any bounded displacement interval, and the variance controls the complementary tails. The quantitative form follows from Canfield, Janson and Zeilberger, Theorem 5.5, applied to two-letter inversions. The sum of the selected positions is that inversion statistic up to an affine change of sign or origin.

Let $`q_{n,k}`$ and $`q`$ be the generalized quantile maps on $`(0,1)`$ for $`\mu_{n,k}`$ and $`\mu`$. Under weak convergence, $`q_{n,k}(t)\to q(t)`$ for $`0\lt t\lt 1`$ because the Gaussian distribution function is continuous and strictly increasing. Pull the kernels to $`L^2(0,1)`$ by these quantiles. The pulled operators have the same nonzero spectra as the original operators because the pullback is an isometry and the pulled operator vanishes on its orthogonal complement. Dominated convergence gives Hilbert–Schmidt and hence operator-norm convergence to the Gaussian kernel. Applying this reasoning to every admissible sequence gives uniform norm convergence in the fixed $`R\sqrt n`$ window. Outside that window, elementary binomial product ratios give

```math
\frac{d_{n,k}}{D_n}\leq \exp[-c(|k-n/2|-1)^2/n]
```

for an absolute $`c\gt 0`$ when $`|k-n/2|\geq 1`$. Also $`\|T_{n,k}\|\leq 1`$. Choose $`R`$ large enough to make the tail bound smaller than the Gaussian operator norm. Taking the middle weight for a lower bound proves that $`\|G_n\|/D_n\to\|T\|`$, where $`T`$ is the Gaussian operator.

Set $`h(x)=\exp(-b x^2/2)`$, with $`b+vb^2=a^2`$ and $`b\geq 0`$. Gaussian integration gives $`Th=h/(1+vb)`$. This positive eigenfunction also gives the operator-norm upper bound. For a test function $`g`$, weighted Cauchy–Schwarz yields

```math
|Tg(x)|^2\leq \Lambda(a)h(x)\int K_a(x,y)|g(y)|^2/h(y)\,d\mu(y).
```

Integrating and using symmetry gives $`\|Tg\|_2^2\leq\Lambda(a)^2\|g\|_2^2`$. Since $`1/(1+vb)=\Lambda(a)`$, the eigenfunction attains this bound. The finite-block converse is $`F\leq \|G_n\|/M`$ for any encoder and decoder, so it gives the stated limsup.

## A fidelity baseline for one sector

Encoding in the entire middle-weight sector gives fidelity $`\iint K_a(x,y)\,d\mu_{n,k}(x)\,d\mu_{n,k}(y)`$ with identity decoding on this sector. Its limit is

```math
\mathbb E e^{-a^2(X-Y)^2/2}=(1+a^2/24)^{-1/2},\qquad X,Y\stackrel{\rm iid}{\sim}N(0,1/48).
```

For the central fraction $`c\in(0,1)`$ of this sector, the analogous uniform code gives the kernel-pair expectation for the Gaussian distribution conditioned on its central mass $`c`$.

## Flagged compression attains the converse for $`\tau\leq\Lambda(a)`$

Fix $`c\gt 0`$ and $`M=\lfloor cD_n\rfloor`$. Choose $`L=\lfloor n^{1/4}\rfloor`$ distinct weights within $`O(n^{1/4})`$ of the middle. Their dimensions are all $`D_n(1+o(1))`$ uniformly, by the binomial product ratios. Set $`m=\min\{M,\min_\ell d_{n,k_\ell}\}`$. In each selected sector, sort all basis strings by $`S`$ with an arbitrary stable tie breaking and keep its $`m`$ central ranks. Let $`X_{\ell,j}`$ be the scaled sum of retained rank $`j=1,\dots,m`$. The retained empirical quantiles converge to

```math
q_c(t)=q\big((1-p)/2+pt\big),\qquad p=\min\{c,1\}.
```

This convergence holds for the pulled kernels in Hilbert–Schmidt norm, uniformly over selected weights, by the same quantile argument as before. The selected ranks differ by at most a rounding unit from exact central mass. This changes the argument of the original quantile by $`o(1)`$ for each fixed $`0\lt t\lt 1`$.

Use the common positive profile

```math
\psi(t)=h(q(t))/\|h\|_{L^2(\mu)},\qquad
u_j=\frac{\psi((j-1/2)/m)}{\sqrt{\sum_{i=1}^m\psi((i-1/2)/m)^2}}.
```

For any sector, denote its retained physical strings by $`|x_{\ell,j}\rangle`$. Put $`s_\ell=\lfloor\ell M/L\rfloor`$ for $`\ell=0,\dots,L-1`$. Using logical indices modulo $`M`$, define branch operators

```math
A_\ell=\sqrt{M/L}\sum_{j=1}^m u_j\,|x_{\ell,j}\rangle\langle j+s_\ell|.
```

The positive matrix $`Q=\sum A_\ell^\dagger A_\ell`$ is diagonal. Its entries are averages of translates of one common array $`\alpha`$ whose first $`m`$ entries are $`M u_j^2`$ and whose remaining entries are zero. The array has mean one and bounded cyclic total variation at fixed $`a,c`$. This follows from boundedness and unimodality of $`\psi^2`$ and $`M/m=O(1)`$. The translates indexed by $`s_\ell`$ approximate the uniform distribution on cyclic logical indices with an error of at most $`2/L`$ on each consecutive interval. Indeed, the condition that $`\lfloor\ell M/L\rfloor`$ lie in an integer interval is an interval condition on $`\ell/L`$ with the same length fraction. On a cyclic interval the discrepancy is at most the sum of the two endpoint errors. Summation by parts applied to the common array gives

```math
\|Q-I\|_\infty\leq \frac{2}{L}\mathrm{TV}_{\rm cyclic}(\alpha)=o(1).
```

For large $`n`$ define the encoder by the Kraus operators $`A_\ell Q^{-1/2}`$. It is trace preserving exactly. The decoder measures Hamming weight, which the channel preserves, and in sector $`k_\ell`$ returns each retained physical rank to logical index $`j+s_\ell`$. A trace-preserving completion may send unused outcomes to a fixed logical state. This encoder and decoder operate on the same $`n`$ physical slots as the converse. The branch label is part of the block, and no separate message, calibration record, feedback or shared randomness passes between the parties. Local storage of $`L`$ possible branch labels and the local weighting and rank operations are part of the construction. The argument gives the information-theoretic protocol without a synthesis cost claim for its real weights.

Without the final diagonal normalization the maximally entangled overlap is

```math
\frac{1}{ML}\sum_{\ell=0}^{L-1}\sum_{i,j=1}^m u_i u_j K_a(X_{\ell,i},X_{\ell,j}).
```

This follows by expanding the code channel on logical basis matrix units. Each of its branch amplitudes gains a factor $`1+o(1)`$ uniformly under $`Q^{-1/2}`$. The displayed sum is nonnegative term by term, so the normalization changes the eventual fidelity by $`o(1)`$. The sampled profiles converge in $`L^2(0,1)`$ because $`\psi`$ is bounded with continuous extension to the endpoints. Therefore the achievable limiting fidelity is

```math
\frac{p}{c}\int_0^1\!\int_0^1\psi(t)K_a(q_c(t),q_c(u))\psi(u)\,dt\,du.
```

For $`c\geq 1`$ this is exactly $`\Lambda(a)/c`$. Hence if $`\tau\lt \Lambda(a)`$, every $`1\leq c\lt \Lambda(a)/\tau`$ is asymptotically feasible with fidelity strictly above $`\tau`$. This matches the limsup.

If $`\tau=\Lambda(a)`$, the restriction $`\tau\lt 1`$ implies $`a\gt 0`$. For any $`c\lt 1`$, the function $`q_c`$ strictly contracts every distance between two quantiles compared with $`q`$. In detail, $`q'`$ increases as the distance from $`1/2`$ grows, so $`q_c'(t)=c q'((1-c)/2+ct)\lt q'(t)`$ for $`0\lt t\lt 1`$. The Gaussian kernel is strictly decreasing in positive distance, and $`\psi\gt 0`$ on $`(0,1)`$. The limiting overlap is therefore strictly larger than $`\Lambda(a)`$ for every $`c\lt 1`$. Letting $`c`$ increase to one yields the matching feasible dimension at the threshold.

For $`\tau\gt \Lambda(a)`$, the same construction can use the positive top eigenfunction of $`K_a`$ for the Gaussian distribution conditioned on its central mass $`c\lt 1`$. The eigenfunction is bounded and Lipschitz on the compact support, directly from its integral eigenvalue equation and the bounded kernel derivative. Its square therefore has bounded variation, so the balancing proof still applies. The achievable limiting fidelity is the top eigenvalue of that truncated kernel operator. The transposition limsup remains valid. These two expressions leave a high-fidelity constant gap.
