# Related results and attribution

[Scientific account](../science/README.md) · [Bibliography](sources.bib)

## Erasure and assistance

* [Bennett, DiVincenzo and Smolin](https://arxiv.org/abs/quant-ph/9701015) established the unassisted erasure capacity. This is our zero-message endpoint. [Wilde](https://arxiv.org/abs/1106.1445v8), Exercise 5.2.6 and Proposition 24.7.1, gives the dilation and the ordinary capacity argument.
* [Smolin, Verstraete and Winter](https://arxiv.org/abs/quant-ph/0505038), Theorem 8, give the fully environment-assisted capacity with unlimited classical reporting. Maximizing the smaller of input and receiver entropy gives the smaller of one and the sum of survival probability and binary loss entropy here. The maximally mixed input attains both individual maxima.
* [Partial Monitoring Capacity](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/blob/8d1970ffa3dd0b3e5b4cf661911e8b5c1ea5549e/science/capacity.md) also covers the unlimited-message endpoint for **repeated fixed blocks** with deterministic records. The joint degradation condition holds because one can read the coarse label from the receiver and discard the rest to simulate the inaccessible register jointly with the helper. The helper flags kill cross-mask terms on tracing out the receiver. For a block of length $`b`$, the inaccessible entropy is $`H(Z)`$ and the joint receiver–helper entropy is the input entropy plus $`H(Z)`$. Maximally mixed inputs maximize the receiver entropy at $`H(M)+bu`$. This recovers the receiver bound after subtraction. The additional constraints here are a finite alphabet and the possibility of a single nonrepeating partition.
* [Noisy Environment Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/9f34b9e82d42f27c8f71e9d3c198c0e561246477/science/rate.md) studies full-space recovery with orthogonal unitary errors and a noisy classical link. Here the helper receives lost quantum data and the encoder may introduce redundancy.

## Merging

[Horodecki, Oppenheim and Winter](https://arxiv.org/abs/quant-ph/0512247), Proposition 4 and equation (17), supply the one-shot measurement and recovery estimate. Their sender is the helper here. Their reference is our untouched logical half. Their inverse purity parameter is our receiver support size when the receiver spectrum is flat. Theorem 8 explains the communication cost of merging many identical states. Conditional states of an arbitrary record need not be identical. The [construction](../science/coding.md) therefore uses the one-shot statement with local padding, and bounds both message cost and purity on the same cells.

## Why the slopes look familiar

[Mamindlapally and Winter](https://arxiv.org/abs/2202.02184), Theorem 6, determine an erasure region for combined classical and quantum coding with shared entanglement. The numerical slopes of the report bound have a direct precedent there. In their qubit inequalities substitute zero classical payload, net qubit rate $`q-c/2`$ and ebit consumption $`c/2`$ for a nonnegative putative cost $`c`$. The resulting constraints for some $`0\le t\le1`$ are

```math
2q-c\le u(1+t),\qquad
q-c\le(1-2p)t,\qquad
q-c\le u-pt.
```

For $`p\le1/2`$, the second gives $`c\ge q+2p-1`$. For $`p\gt1/2`$, it gives $`c\ge q`$. Eliminating $`t`$ between the first two also gives $`pc\ge(3p-1)q-(2p-1)u`$. The active boundaries are attained algebraically by linear interpolation between the corresponding corners. At low loss these are $`(q,c,t)=(1-2p,0,1),(1,2p,1)`$. At high loss use $`(0,0,0),(u,u,0),(1,2p,1)`$.

This comparison concerns rate inequalities. The parties here start with zero ebits. A physical device must create a usable conditional state by measuring the actual routed outputs, under the specified irreversible record. The [subset argument](../science/converse.md) and the shared-cell construction give the operational result directly.

## Finite error

[Tomamichel, Berta and Renes](https://arxiv.org/abs/1504.04617), Result 2 and the erasure achievability proof, give the binomial dimension cutoff for ordinary erasure with classical post-processing between sender and receiver. The counting and normal approximation have that precedent. In the [paired experiment](../science/pairs.md) the sender has no such role. Even a one-loss pair with four receiver dimensions fails perfect four-dimensional transmission. The additional step is to attain the binomial cutoff with a capped helper report by retaining a coherent set of paths across pairs.

[Quantum Erasure Converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/1882031e87316637e8fe802f8241d671ae308f0c/science/threshold.md) instead compares competing recovery scores of unassisted codes. The path superpositions in this experiment prevent treating the decoder as a family of independent decoders for fully measured masks.

These comparisons concern the stated resources and proofs. They do not establish exhaustive priority.
