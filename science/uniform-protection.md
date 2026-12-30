# One recovery for every input and every drift

Use the [drift-set model](extension.md) of fixed polynomial degree $`q`$, $`D=2^n`$ and nonempty coefficient set $`A`$ on the torus. Write $`K`$ for its unit packing number in the metric

```math
d(a,b)=\max_{0\le j\le q} n^{j+1/2}\,\mathrm{dist}(a_j,b_j).
```

For fixed $`0\lt\epsilon\lt1`$ there exist a single encoder and a single decoder of logical dimension $`\Theta_{q,\epsilon}(D/K)`$ with half-diamond error at most $`\epsilon`$ for every $`a\in A`$. The upper bound follows from the [Bell-input converse](extension.md), since testing a Bell input and then its projector costs at most the diamond error. The issue is uniform protection of all logical vectors by the same recovery.

## Small groups with the same phase geometry

Choose a maximal $`\delta`$-separated net $`a_1,\ldots,a_J`$ inside $`A`$. Its size is $`J\le C(q,\delta)K`$ by packing and is polynomial in $`n`$. Write $`z_j(x)=\exp(i a_j\cdot T(x))`$ for the [occupation moments](polynomial-drift.md). Let $`v_j`$ be the unit vector of these phases on the full cube with amplitudes $`D^{-1/2}`$. For a group $`G`$ of $`L=\lceil C J\rceil`$ distinct words let $`u_j`$ be the analogous vector on $`G`$ with amplitudes $`L^{-1/2}`$. Denote the two Gram matrices by $`H`$ and $`H_G`$, respectively.

Fix a small constant $`\tau\gt0`$. A uniform group satisfies, with probability at least three quarters for large enough $`C,n`$,

```math
\sup_{p}\|P^{1/2}(H_G-H)P^{1/2}\|_1\le\tau,
\qquad P=\mathrm{diag}(p)
```

where $`p`$ ranges over all probabilities on the net. To prove this, first sample independently with replacement. For fixed $`p`$ the weighted empirical Gram matrix is an average of independent rank-one states. Its expected squared Hilbert–Schmidt deviation is at most $`1/L`$, so the expected trace norm is at most $`\sqrt{J/L}`$. Changing one sample changes that norm by at most $`2/L`$. The bounded-difference inequality gives failure at threshold $`\tau/2`$ at most $`\exp(-c L\tau^2)`$ for large enough $`C`$.

Cover the positive part of the unit sphere of vectors $`\sqrt p`$ by a Euclidean $`\tau/8`$-net of size at most $`(1+16/\tau)^J`$ using disjoint balls. Each weighted Gram matrix is a mixture of phase-modulated vectors $`\sqrt p`$ and changes in trace norm by at most twice the vector distance. A union bound proves the assertion for the difference. Collisions in sampling have probability at most $`L^2/(2D)=o(1)`$. Conditioning them away gives the uniform group.

Also require the group average of

```math
\sum_{j=0}^q\frac{|T_j(x)-\mathbb E T_j|^2}{n^{2j+1}}
```

to be bounded by a fixed $`C_q`$, where expectations use the entire cube. The expected average is bounded in terms of $`q`$ by independence of the bits. Choose $`C_q`$ large enough for failure probability at most one quarter. Partition a random permutation into full groups of length $`L`$ and discard leftovers. By expectation a partition keeps at least half the groups satisfying both requirements. No simultaneous success event across exponentially many groups is needed.

## Aligning each group without measuring its label

For a retained group and any prior $`p`$, purify the weighted Gram states by attaching labels to the respective phase vectors with amplitudes $`\sqrt{p_j}`$. The reduced states on the labels are the transposed weighted Grams. Their trace norm difference is at most $`\tau`$. By Uhlmann's theorem and the fidelity bounds there exists a contraction $`V`$ from the group to the full cube satisfying

```math
\sum_j p_j\,\mathrm{Re}\langle v_j,V u_j\rangle\ge1-\tau/2 .
```

The payoff is real bilinear on two compact convex sets, priors and contractions. Finite-dimensional minimax gives a single contraction meeting that bound for **each** net point. Complete it to an isometry by appending the orthogonal component $`\sqrt{I-V^\dagger V}`$. With $`v_j`$ embedded in the first summand, each image lies within Euclidean distance $`\sqrt\tau`$ of $`v_j`$.

Encode logical label $`l`$ as the uniform vector of group $`G_l`$. The decoder maps the whole span of that group to label $`l`$ tensored with its specific isometric alignment, using the same auxiliary space for every group. Orthogonal labels allow this direct sum without extracting a classical record. Complete the channel on unused words. For each net point its action before discarding the auxiliary register is within operator norm $`\sqrt\tau`$ of identity tensored with $`v_j`$. Indeed the squared errors add with the squared logical amplitudes because labels remain orthogonal. The same argument holds with an arbitrary reference.

For a drift within $`\delta`$ of $`a_j`$, choose circular representatives of coefficient differences and remove the common phase given by their product with the full-cube mean moments. The extra squared vector error per group is at most $`(q+1)C_q\delta^2`$ by the group moment bound and $`|e^{it}-1|\le |t|`$. It is uniform in the logical label. Choose $`\delta`$ and $`\tau`$ to make the sum of the two vector errors at most $`\epsilon`$. Trace distance of purifications is at most their vector distance. Tracing out the auxiliary register proves the diamond guarantee. Finitely many smaller lengths can use dimension one with adjusted constants.

## Check and scope

If the only uncertainty is the full common phase, $`K=\Theta(\sqrt n)`$. The dimension matches the middle-weight code in order. For a union of $`J`$ isolated subresolution regions with centers separated by at least two metric units and radii below a quarter, $`K=J`$ and the cost is $`\log_2 J+O(1)`$ qubits even for a reference-entangled payload. The [compound-channel literature](https://arxiv.org/abs/0808.1007) studies uniform coding over channel families. Here a single polynomial pattern acts across this finite block. The grouping and isometries are existence constructions with no efficient synthesis guarantee.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_uniform_protection.py) with `python3 verification/check_uniform_protection.py`. Its final line ends in `OK`. The calculation uses two phases and 1024 binary words. The proof handles arbitrary sets of bounded-degree coefficients.

[Learning route](../learning/README.md) · [Project overview](../README.md)
