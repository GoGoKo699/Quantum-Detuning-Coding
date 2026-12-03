# Learning milestones

The first ten milestones build the channel, fidelity criterion and counting tools. The next twenty develop the code, the converse, the two offset models and their critical regime. The [Watrous bridge](anchor-and-bridge.md) provides the background reading and a four-slot example.

## Background and preliminaries

| ID | Central question | Understanding target and connection | Depends on | Read |
| --- | --- | --- | --- | --- |
| M01 | What data does a synchronized qubit block supply? | Explain why labeled slots and agreement on their spacing can coexist with an unknown relative oscillator phase. | — | [Model](../science/model.md) |
| M02 | How does a physical phase become a logical error? | Compare its effect on the population of one basis state and the relative phase in a superposition. | M01 | [Model](../science/model.md), Watrous §2.1 |
| M03 | How do common phase and detuning act across a block? | Compute a basis string's phase from its weight and the sum of its occupied positions. | M01–M02 | [Model](../science/model.md) |
| M04 | What channel describes an unknown draw of those phases? | Average the unitary effect on each basis coherence and identify the resulting Schur multiplier. | M02–M03 | [Model](../science/model.md), Watrous §4.1.3 |
| M05 | What is the role of the untouched reference? | Explain how preserving entanglement detects phase errors hidden from basis-state tests. | M02, M04 | [Watrous bridge](anchor-and-bridge.md), Watrous §3.2 |
| M06 | Which encoders and decoders can the converse cover? | Describe a channel using Kraus operators and explain why a general encoding can produce a mixed joint state with the reference. | M04–M05 | [Model](../science/model.md), Watrous §2.2.2 |
| M07 | What quantity survives arbitrary local decoding as an upper bound? | Distinguish partial transpose from physical processing, and apply trace-norm contraction to the subsequent decoder. | M05–M06 | [Coding proof](../science/coding.md), Watrous §3.3.2 |
| M08 | How large is one weight sector? | Connect the number of weight-$`w`$ binary strings to a binomial coefficient and locate the largest sector near half filling. | M03 | [Coding proof](../science/coding.md) |
| M09 | Why is a typical position-sum spread of order $`n^{3/2}`$? | View a fixed-weight string as a uniform sample without replacement from the slot positions, retaining their spacing in the variance. | M03, M08 | [Coding proof](../science/coding.md) |
| M10 | What does a fixed-error block guarantee mean? | Express the objective in terms of the largest logical dimension for one whole noisy train, counting even slots used as in-block pilots. | M01, M05–M06 | [Model](../science/model.md), Watrous §8.2 |

## Narrative and innovation

| ID | Central question | Understanding target and connection | Depends on | Read |
| --- | --- | --- | --- | --- |
| M11 | Which superpositions remove both phases exactly? | Work through the four-slot pair and identify why equal weight and equal position sum both matter. Then check the same two constraints for the Fock pair. | M03–M05 | [Watrous bridge](anchor-and-bridge.md), [Coding proof](../science/coding.md), [Kerr application](../science/affine_kerr_application.md) |
| M12 | Why does a fixed error tolerance permit more strings? | Replace a single position sum with a narrow band and bound the worst relative phase across it. | M04, M10–M11 | [Coding proof](../science/coding.md) |
| M13 | How many logical basis states fit in the band? | Use fixed-weight local counting to relate band width, central shell size and code dimension. | M08–M09, M12 | [Coding proof](../science/coding.md) |
| M14 | Can a code preserve coherence for every logical input? | Express the decoded reference fidelity as an average over all pairs, weighted by the logical basis probabilities. | M04–M05, M12 | [Coding proof](../science/coding.md) |
| M15 | How can the permitted strings be listed with polynomial resources? | Derive the suffix count from separate choices of zero and one for the next slot, carrying both residual constraints. | M03, M13 | [Encoding circuit](../science/circuit.md) |
| M16 | How does a rank become a codeword? | Compare a rank with the smaller prefix population and update the rank coherently while writing each slot. | M15 | [Encoding circuit](../science/circuit.md) |
| M17 | How does the decoder clear auxiliary registers? | Invert the prefix computation and use a validity check to define a physical map on the rest of the received space. | M06, M16 | [Encoding circuit](../science/circuit.md) |
| M18 | Where do the circuit costs come from? | Account for the size and precision of the classical counts, the reversible arithmetic and the extra registers used during encoding. | M15–M17 | [Encoding circuit](../science/circuit.md) |
| M19 | How can an arbitrary input be compared to the Schur matrix? | Expand a pure joint state in carrier basis strings and bound its partially transposed output using the norms of the reference vectors. | M04, M07 | [Coding proof](../science/coding.md) |
| M20 | How does the norm bound imply a limit on logical dimension? | Use convexity for mixed encoders, contraction for decoders and the swap operator obtained by transposing the maximally entangled target. | M05–M07, M19 | [Coding proof](../science/coding.md) |
| M21 | What limits the row sum of the Gaussian Schur matrix? | Combine the largest fixed-weight sector and the largest individual position-sum shell with the summable offset kernel. | M08–M09, M13, M20 | [Coding proof](../science/coding.md) |
| M22 | When does detuning add logarithmic redundancy? | Combine the encoder and converse, locating the point where the coherent band reaches the natural position-sum spread. | M12–M14, M21 | [Coding proof](../science/coding.md) |
| M23 | How does the construction handle a deterministic offset? | Bound the real part of each retained coherence uniformly over the allowed offsets. | M12, M14 | [Coding proof](../science/coding.md) |
| M24 | Why does averaging provide a worst-case converse? | Relate uniform success to success under an admissible triangular offset law, then trace the square-sinc kernel back to two independent uniform draws. | M20–M21, M23 | [Coding proof](../science/coding.md) |
| M25 | Why can an arbitrarily small positive offset range matter at zero error? | Connect the span of the phase operators to the separate projectors on joint weight and position-sum sectors. | M04, M11, M20 | [Coding proof](../science/coding.md) |
| M26 | What is the largest exact code after arbitrary encoding and recovery? | Explain why each nonzero correctable compression of a joint-sector projector requires room for the full logical dimension in that sector. | M06, M25 | [Coding proof](../science/coding.md) |
| M27 | What becomes continuous at the critical scale? | Standardize the middle-weight position sum, recover its Gaussian variance and see how that law acts on the Schur kernel. | M09, M21–M22 | [Critical regime](../science/crossover.md) |
| M28 | What can the whole middle-weight sector achieve there? | Compute the limiting fidelity from two independent draws of the normalized position sum and compare it with restricting the sector to a band. | M14, M27 | [Critical regime](../science/crossover.md) |
| M29 | Which part of the critical converse can be evaluated explicitly? | Connect shell aggregation to the Gaussian integral operator and use its positive eigenfunction to read off the limiting transposition bound. | M19–M21, M27 | [Critical regime](../science/crossover.md) |
| M30 | How does one block carry a label for its own compression branch? | Read out the weight without resolving the transmitted amplitudes within that sector. Explain how column normalization makes the multi-sector encoder trace preserving, and locate the fidelity range where it reaches the converse. | M06, M14, M20, M27–M29 | [Critical regime](../science/crossover.md) |
