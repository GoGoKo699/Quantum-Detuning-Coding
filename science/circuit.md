# Coherent encoding by rank and unrank

Start with an unknown state of $`m`$ logical qubits and locally initialized work registers. The public circuit parameters are the number of carriers $`n`$, a Hamming weight $`w`$, and inclusive integer endpoints $`L,U`$ for the sum of occupied positions. Let the band consist of the strings $`x`$ that satisfy

```math
\sum_{j=1}^n x_j=w,\qquad L\le \sum_{j=1}^n jx_j\le U.
```

Take the first $`2^m`$ strings in lexicographic order, where $`m`$ is the largest integer for which there are at least $`2^m`$ strings in the band. When the band contains a single string, $`m=0`$. Passing from the whole band to this power-of-two dimension costs less than one logical qubit and preserves the fidelity guarantee, which holds for every pair of strings in the band. The decoder returns an $`m`$-qubit state on every input.

## Count the suffixes

At site $`i`$, let $`k`$ be the number of ones still to place and let $`p`$ be the accumulated index sum. Let $`D_i(k,p)`$ count all continuations from sites $`i`$ through $`n`$ that complete the string within the band. Initialize and fill the table backwards.

```math
\begin{aligned}
D_{n+1}(k,p)&=\mathbf 1_{\{k=0,\ L\le p\le U\}},\\
D_i(k,p)&=D_{i+1}(k,p)+D_{i+1}(k-1,p+i).
\end{aligned}
```

An out-of-range table entry is zero. The first term counts the completions beginning with a zero at site $`i`$, and the second counts those beginning with a one. The band size is $`D_1(w,0)`$. The table uses at most $`O(n^4)`$ entries, with $`n+1`$ bits per entry, since the site, remaining weight and running sum have ranges of size $`O(n)`$, $`O(n)`$ and $`O(n^2)`$, respectively. The classical table uses $`O(n^5)`$ bits and can be generated with $`O(n^5)`$ bit operations.

Given a valid rank $`r`$, start at $`(k,p)=(w,0)`$. At site $`i`$ compare $`r`$ with $`D_{i+1}(k,p)`$. If $`r`$ is smaller, output a zero. Otherwise output a one, subtract $`D_{i+1}(k,p)`$ from $`r`$, decrement $`k`$, and add $`i`$ to $`p`$. Each surviving rank falls within the selected branch's count by the recurrence. Consequently the final residual rank is zero and the output belongs to the band. Ranking performs the inverse enumeration. It scans the given bits while adding $`D_{i+1}(k,p)`$ to the rank whenever a one is read, and updates $`k,p`$ with that bit. Check the final $`k,p`$ and compare the full rank with $`2^m`$ to determine membership in the selected code.

## Compile the reversible operations

For each site, hardwire the table as an XOR lookup. Scan the $`O(n^3)`$ possible addresses $`(k,p)`$. For each address, compute equality using the known address bits, XOR the corresponding constant into the value register under the equality flag, then reverse the equality computation. The XOR operation is defined on every input, and an address absent from the table contributes zero. Equality uses $`O(\log n)`$ elementary gates and reusable work qubits. Copying each constant requires at most $`n+1`$ controlled bit flips. Thus one lookup uses $`O(n^4)`$ NOT, CNOT and Toffoli gates. Reversible comparisons and controlled additions or subtractions use $`O(n)`$ additional gates and workspace per site with ripple arithmetic. The updated bit is retained during reversal. An unranking step clears its lookup value before updating its address. Ranking similarly clears the lookup value before updating its address.

With working copies of the input variables, implement the forward computation, copy its result to a separate register with controlled bit flips, and reverse the computation. This gives clean XOR evaluators for the unrank function $`f`$ and for the rank-and-membership pair $`(g,h)`$. On selected strings $`x`$, $`h(x)=1`$ and $`g(x)`$ is the rank. On every other string set $`h(x)=0`$ and $`g(x)=0`$. Working arithmetic can be modular. On selected strings it follows the exact integer computation. Use a weight-register modulus larger than $`n`$. A final modular weight of zero is then equivalent to having placed exactly $`w`$ ones, even for inputs whose running weight went below zero. The running sum is always at most $`n(n+1)/2`$ and never wraps. Reversal cleans the work registers in both branches.

To encode, evaluate $`f`$ into the initialized carrier register. Evaluate $`g`$ back into the input rank register to clear it. This operation carries the full input superposition into the band with no measurement.

To decode, evaluate $`(g,h)`$ into fresh registers. If $`h=1`$, XOR $`f(g)`$ into the carrier register, which then contains all zeros. A temporary clean evaluation of $`f`$ followed by bitwise Toffoli gates implements this conditional XOR and is then reversed. Discard the carriers and membership flag, and return the rank register. Every codeword leaves the same discarded registers, so this procedure preserves coherence on the code subspace. On its orthogonal complement it returns the fixed logical zero state. The trace over the flag defines the action on coherences between those subspaces and gives a deterministic CPTP decoder.

Each full encoder and decoder uses at most $`O(n^5)`$ exact elementary gates and $`O(n)`$ local work qubits. The bound counts the hardwired lookup gates and uncomputation. The circuit requires only classical compile-time descriptions of the band and transmits exactly $`n`$ physical qubits. Its gate count uses all-to-all two-qubit connectivity and makes no hardware routing claim. The bound also holds in Clifford+T up to a constant factor per Toffoli.

## Polynomial moment bands

The [polynomial-drift code](polynomial-drift.md#implementing-the-band) extends the completion-count recurrence to a vector of fixed-degree binomial moments. The table and circuit remain polynomial-size for every fixed degree, with the stated classical hardwiring and reversible arithmetic; the affine gate count in this page is not a bound independent of the number of moments.
