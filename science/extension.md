# What a drift set costs

Take the [polynomial model](polynomial-drift.md) with arbitrary channels for encoding and decoding, every slot charged, and fixed entanglement infidelity ε strictly between zero and one. Write D = 2ⁿ. A nonempty set A of possible coefficient vectors on the (q+1)-torus can vary with n. It includes the common phase coordinate. Use circular distances in radians and set

    d(a,b) = max over j=0,…,q of n^(j+1/2) dist(a_j,b_j).

Let K be the maximum size of a subset separated by at least one. For fixed q and ε the maximal logical dimension is between c D/K and C D/K, uniformly in A. The metric is a code-size tool, not a requirement to estimate the drift. For product intervals this gives the earlier bounded-width law. A finite union of widely separated small clusters pays for their number, irrespective of the empty space between them.

## Converse from a physical comparison channel

For uniform binary X let χ(a) be the mean of exp(i a·T(X)), where T is the vector of binomial occupation moments. Its modulus is the product of the absolute cosines of the half slot angles. The [near-integer estimate](polynomial-moments.md#controlling-near-integer-polynomial-phases) implies

    |χ(a)| ≤ exp(−c d(a,0)²) + exp(−c n).

Indeed each factor is at most exp(−c times the squared distance of the slot phase in turns to an integer). Either the sum exceeds a small multiple of n or the estimate controls each scaled coefficient by a constant times the square root of the sum. Constants absorb conversion from turns.

Average the K packed channels. This gives entrywise multiplication by a positive matrix G, the average of K outer products of phase vectors of length √D. Its nonzero eigenvalues are those of the K-by-K character Gram matrix scaled by D/K. Each unscaled absolute row sum is bounded. A ball of radius h contains O((1+h)^(q+1)) separated points by disjoint half-sized boxes, and K is polynomial in n. Thus G ≤ C(D/K) I. Entrywise multiplication by the positive difference is completely positive, so any encoder and decoder have average Bell fidelity at most C(D/K) times their fidelity under complete basis dephasing. The latter is at most 1/M for logical dimension M by separability. This proves the upper bound.

## An encoder that serves every prior

Fix a small constant δ. A maximal δ-separated net inside A has J ≤ C(q,δ)K points by the same volume argument. Let L = ceil(C₁J) and M = floor(D/L). Partition a random permutation of the D strings into M successive groups of L, dropping the leftover. Encode each logical basis vector as the uniform superposition on its group. For large n, M is exponential. Smaller n are absorbed in the constants.

For any net pair, write z(x) for its relative phase and z̄ for the full mean. With positive probability the same partition satisfies for every pair

    (1/M) Σ_groups |mean_group z − z̄|² ≤ 2/L.

The expectation is at most 1/L by sampling without replacement. A transposition changes two group means by at most 2/L each, hence changes the average by at most 16/(ML). Expose the permutation sequentially. Completions with different next values couple by one transposition. The bounded-difference martingale inequality at deviation 1/L gives failure at most exp(−c M²/D), enough for all J² pairs. Keep one successful partition. No sender randomness needs to be shared.

For any prior p on the net, dilate the averaged channel by placing the label j coherently in the environment with amplitude √p_j. On a Bell input the reference and environment state is diagonal in the reference basis because groups are disjoint. For each reference label the environment matrix has entries √(p_j p_k) times the within-group mean of the relative phase. Replace each mean by its full mean to obtain a product state with the same uniform reference. The average squared Hilbert–Schmidt error of the conditional matrices is at most 2/L, since the pair weights sum to one. Rank at most J and Cauchy give joint trace norm error at most √(2J/L). By purification overlap (Uhlmann's theorem), a recovery exists with Bell infidelity at most this norm: purify the product with a perfect Bell pair, align purifications on the receiver, and discard the auxiliary output. Choose C₁ large enough for error ε/3. The recovery may so far depend on p.

Bell fidelity is affine in both the prior and recovery channel separately. Compact convex minimax for the finite simplex and the Choi matrices of channels now gives a single recovery with net infidelity at most ε/3. Only the decoder is mixed in this step.

## Between net points

For a neighboring pair center the relative phase by its uniform mean angle. Its mean square over all strings is O_q(δ²), by independence of the bits and the slotwise bound O_q(δ/√n). Use circular representatives of the coefficient differences, allowed because T is integral. The encoded Bell test gives equal probability to ML ≥ D/2 strings. Its squared vector distance after the harmless global phase correction is at most twice that mean square, using |exp(iu)−1| ≤ |u|. Trace distance after the same recovery is therefore O_q(δ). Choose δ before C₁ so the total error is at most ε. The argument also works for nonclosed A. It makes no efficiency claim and does not upgrade the criterion to worst-input diamond error.

The coding step uses elementary sampling, purification and channel minimax. Compare the [independent-width construction](polynomial-drift.md) and [compound-channel coding](https://arxiv.org/abs/0808.1007). Here the entire block sees one pattern, and the cost of resolving the family is retained to bounded additive error.

[Overview](../README.md)
