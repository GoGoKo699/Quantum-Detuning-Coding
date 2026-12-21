# Counting the occupation moments of binary words

The [polynomial-drift channel](polynomial-drift.md) couples to the binomial moments of a bit string. On choosing its bits independently and uniformly, write

```math
T_j=\sum_{i=1}^n \binom{i}{j}X_i,\qquad X_i\in\{0,1\},\qquad
j=0,\ldots,q.
```

Here the degree $`q`$ is fixed, and $`\binom{i}{j}=0`$ for $`i\lt j`$. Thus $`T_0`$ is the weight and $`T_1`$ is the position sum. The scale of the standard deviation of $`T_j`$ is $`n^{j+1/2}`$, but concentration in a central box is not enough to control the largest multiplicity of one joint moment vector. The latter needs a lattice estimate.

## Uniform point counts and the local limit

Let $`J`$ be any nonempty subset of $`\{0,\ldots,q\}`$. Define

```math
D_J=\sum_{j\in J}(j+1/2),\qquad
B_J(n)=\mathrm{diag}_{j\in J}(n^{j+1/2}).
```

Let $`d_{J}(s)`$ count the words with $`(T_j)_{j\in J}=s`$, and let $`\mu_{J,n}`$ be the mean of that vector. Its covariance after scaling by $`B_J(n)^{-1}`$ converges to the positive definite matrix

```math
(\Sigma_J)_{jk}=\frac{1}{4j!k!(j+k+1)},\qquad j,k\in J.
```

Indeed the covariance of the unscaled pair is $`\frac14\sum_{i=1}^n\binom{i}{j}\binom{i}{k}`$. The limit is the matrix of the integrals of $`t^j/(2j!)`$ times $`t^k/(2k!)`$ over $`0\le t\le1`$. Those polynomials are linearly independent.

**Moment-counting lemma.** Uniformly over all integer vectors $`s`$,

```math
\frac{n^{D_J}d_J(s)}{2^n}
=g_J\bigl(B_J(n)^{-1}(s-\mu_{J,n})\bigr)+o(1),
```

where $`g_J`$ is the centered Gaussian density with covariance $`\Sigma_J`$. In particular,

```math
\max_s d_J(s)\sim
\frac{2^n n^{-D_J}}{(2\pi)^{|J|/2}\sqrt{\det\Sigma_J}}.
```

The implied upper bound is uniform in the moment vector. For fixed $`q`$ it can also be chosen uniformly over the finitely many subsets $`J`$.

### Controlling near-integer polynomial phases

Use a Fourier variable $`t=(t_j)_{j\in J}`$ in the centered unit torus, each coordinate between minus one half and one half. Complete missing coefficients with zeros. Put

```math
P(i)=\sum_{j=0}^q t_j\binom{i}{j},\qquad
E(t)=\sum_{i=1}^n \|P(i)\|_{\mathbb Z}^2,
```

where $`\|u\|_{\mathbb Z}`$ is distance to the nearest integer. The modulus of the characteristic function of the integer moment vector is

```math
|\varphi_n(t)|=\prod_{i=1}^n|\cos(\pi P(i))|
\le \exp[-cE(t)]
```

for an absolute constant $`c>0`$. We show that for every fixed $`q`$ there are positive constants $`a_q,C_q`$ such that if $`E(t)\le a_qn`$ then

```math
|t_j|\le C_q n^{-j}\sqrt{E(t)/n},\qquad 0\le j\le q.
```

This prevents extra Fourier peaks away from the origin, including peaks that could otherwise affect moments of degree two or more.

Suppose the polynomial has degree at most $`m`$, with $`m\ge1`$. For an integer step $`1\le h\le H=\lfloor n/(2m)\rfloor`$, its $`m`$-fold forward difference is the constant $`t_m h^m`$. This follows from the leading coefficient $`t_m/m!`$ of the binomial polynomial. For every base index $`i\le n-mh`$, the distance of the difference from the integers is bounded by the binomially weighted sum of the distances of the participating $`P(i+kh)`$. By weighted Cauchy–Schwarz,

```math
\begin{aligned}
(n-mh)\|t_m h^m\|_{\mathbb Z}^2
&\le 2^m\sum_{k=0}^m\binom{m}{k}
\sum_{i=1}^{n-mh}\|P(i+kh)\|_{\mathbb Z}^2\\
&\le 4^m E(t).
\end{aligned}
```

Consequently $`\|t_mh^m\|_{\mathbb Z}\le\delta=\sqrt{2\,4^m E(t)/n}`$ at every such integer step. Taking $`h=1`$ gives $`|t_m|\le\delta`$. Choose the low-energy threshold small enough that $`2^m\delta\lt1/2`$. If there were a first step with $`|t_m|h^m>\delta`$, it would have $`h\ge2`$ and $`|t_m|h^m\le 2^m\delta\lt1/2`$. Its distance to the nearest integer would then exceed $`\delta`$, a contradiction. Thus $`|t_m|\le\delta/H^m=O_m(n^{-m}\sqrt{E(t)/n})`$ for sufficiently large $`n`$.

Remove $`t_m\binom{i}{m}`$ from the polynomial. Its new energy is at most

```math
2E(t)+2t_m^2\sum_{i=1}^n\binom{i}{m}^2=O_m(E(t)).
```

This uses the triangle inequality for distance to the integers. The lower-degree coefficients have not changed. Repeat the argument with degree $`m-1`$; the finitely many constant-factor energy increases can be accommodated by choosing $`a_q`$ sufficiently small at the outset. At degree zero the constant polynomial has energy $`n|t_0|^2`$. This proves the bound, including when some of the coefficients initially vanished.

On the low-energy region it follows that

```math
E(t)\ge c_q\sum_{j\in J}n^{2j+1}t_j^2
```

for a positive constant $`c_q`$. On its complement, the characteristic function is exponentially small in $`n`$. Integrating the characteristic function over the unit torus therefore gives the uniform upper bound $`O_q(n^{-D_J})`$ on all point probabilities, without any assumption on the moment values.

### The leading density and maximal multiplicity

Center the characteristic function by its mean and set $`t_j=u_j/n^{j+1/2}`$. At each fixed $`u`$, every $`P(i)=O_q(n^{-1/2})`$, and expansion of the cosine gives

```math
\begin{aligned}
\log\prod_{i=1}^n\cos(\pi P(i))
&=-\frac{\pi^2}{2}\sum_{i=1}^n P(i)^2
+O\left(\sum_{i=1}^nP(i)^4\right)\\
&\longrightarrow -2\pi^2 u^{\mathsf T}\Sigma_Ju.
\end{aligned}
```

The cosine factors are positive here for large enough $`n`$. On the rescaled low-energy region the modulus is dominated by an integrable Gaussian in $`u`$ by the preceding estimate. Extend that portion of the function by zero outside the rescaled torus. Each fixed $`u`$ eventually belongs to the low-energy portion. Dominated convergence gives convergence in the integral of the absolute difference from the limiting Gaussian characteristic function. The omitted high-energy portion has an integral bounded by a polynomial in $`n`$ times an exponentially decaying factor, so it vanishes.

Fourier inversion on the torus, followed by the change of variables from $`t`$ to $`u`$, now gives the displayed local limit. The error bound is uniform in $`s`$ because the Fourier inversion factor has modulus one. There is no lattice-volume correction in the binomial basis: the proof has controlled the entire torus outside the single peak at zero. Evaluating at an integer vector nearest to the mean gives the lower bound on the largest multiplicity; the Gaussian density has its maximum there in the limit, and the uniform estimate gives the upper bound.

## Three examples

For $`J=\{0\}`$, the estimate is the central binomial asymptotic. For $`J=\{0,1\}`$, the constant is $`4\sqrt{3}/\pi`$, agreeing with the [affine counting theorem](coding.md). For the chirped case $`J=\{0,1,2\}`$,

```math
\Sigma_J=
\begin{pmatrix}
1/4&1/8&1/24\\
1/8&1/12&1/32\\
1/24&1/32&1/80
\end{pmatrix},
\qquad \det\Sigma_J=\frac{1}{552960}.
```

The largest joint sector is asymptotic to $`192\sqrt{15}\,2^n/((2\pi)^{3/2}n^{9/2})`$. The binomial choice for the quadratic moment incorporates the identity that $`i^2-i`$ is even. Using powers instead of binomial moments without accounting for this lattice index would give a spurious constant.

The proof works for each fixed finite degree. The estimates are not asserted to be uniform when the degree grows with the block length.
