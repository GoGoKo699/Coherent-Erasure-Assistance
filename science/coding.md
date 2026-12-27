# One code for every loss record

[Model](model.md) · [Upper bounds](converse.md) · [Finite pairs](pairs.md)

First use the received qubits as a classical erasure code, but keep its logical amplitudes coherent. This already reaches the surviving fraction. For higher rates, leave some inputs uncoded and preserve superpositions of the routes. The joint measurement then transfers the missing information without borrowing entanglement.

Throughout take $`0\lt p\lt1`$. Limits of rates below the stated boundaries suffice. Round all physical and logical block lengths to integers, with strict slack before taking limits.

## Reaching the surviving fraction

The ordinary unassisted erasure theorem gives rate $`\max(1-2p,0)`$ at zero cost. Its use is legitimate for every log because the receiver marginal is unchanged. For the next endpoint choose an injective binary matrix $`G`$ with $`n`$ rows and $`k`$ columns and encode

```math
|x\rangle\longmapsto |Gx\rangle,
\qquad k=\lfloor nu-n^{2/3}\rfloor.
```

Measure the entire mask locally. Denote the surviving and erased row restrictions by $`G_B,G_E`$. With high probability $`G_B`$ has full column rank, so the receiver can invert $`G_B x`$ coherently. Measuring the lost qubits in the X basis with outcome $`y`$ multiplies the amplitude of $`x`$ by a common normalization and the phase

```math
(-1)^{y^\mathsf{T}G_E x}=(-1)^{(G_E^\mathsf{T} y)^\mathsf{T}x}.
```

The helper sends whichever is shorter, $`y`$ or $`G_E^\mathsf{T} y`$. Both parties know the length from the mask. The receiver cancels the sign with local Z gates. This restores arbitrary superpositions and correlations with the reference. Use a fixed allocation just above $`n\min(p,u)`$ bits, pad short answers, and reuse a default value on overflow or rank failure. The receiver knows these exceptional events too. Their probability tends to zero.

For existence take independent fair matrix entries. With a rectangular excess of $`a`$ rows, the probability of a nonzero kernel is at most $`2^{-a}`$ by a union bound. Apply the transpose version for excess columns. Dropping $`a`$ rows or columns on the smaller side also bounds a rank deficit of more than $`a`$ in near-square cases. Concentration of the loss count and averaging fix deterministic full-column-rank encoders with the required typical behavior.

Time sharing the two endpoints gives the portion up to $`q=u`$ of the inverse cost $`r_p(q)`$. Measuring all masks removes any coupling introduced by the common log, and the original mask probabilities factor. The reports concatenate into a single message. At a limiting budget take slightly smaller rates to cover rounding, or use the zero-message theorem directly.

## Keeping paths coherent

Take a desired rate $`u\lt q\lt1`$ with $`q\lt u+s`$ and $`R\gt r_p(q)`$. On a fraction

```math
\lambda=(q-u)/p
```

of the positions send raw input qubits. On the rest use the same binary embedding at limiting rate $`u`$. This is one block-diagonal binary matrix, with the identity on the raw part. The number of logical bits is $`k=nq+o(n)`$ and $`K=2^k`$. With $`b,e`$ the respective binary ranks of the receiver and helper restrictions of this whole matrix, the preceding rank argument gives convergence in probability

```math
b/n\to u,\qquad e/n\to v=\lambda p+(1-\lambda)\min(p,u).
```

In particular $`q+v-u=r_p(q)`$. These statements hold for the unconditional mask, so the choice of code needs no favorable assumption on the record.

**Refine without reading positions.** Locally project the flags onto the same cell specified by $`Z`$ and $`T=(|M|,b,e)`$. Each cell consists of equally weighted masks, since the weight is fixed. If its size is $`c`$, then

```math
\log_2 c=nH_n+\log_2 P(T\mid Z).
```

For any fixed $`\delta\gt0`$ the probability that the last term is below $`-n\delta`$ is at most $`(n+1)^3 2^{-n\delta}`$. Sum small probabilities over possible refinements separately for each label, then average. Thus $`(\log_2 c)/n\ge s-2\delta`$ with probability approaching one. The same proof works for any polynomial number of refinements.

**Read the spectra.** Conditional on the cell the state of reference, receiver and helper is pure. The outside register has one fixed label. Each path is an isometry with a common input, so conditioning preserves the uniform reference. For a given path the uniform logical mixture projects onto a uniform image of a binary matrix. Tracing out the opposite party kills cross terms between paths because its flags distinguish the masks. Consequently the two reduced states are flat on supports of dimensions

```math
D=c\,2^b\quad\text{at the receiver},\qquad d=c\,2^e\quad\text{at the helper}.
```

This factor of $`c`$ is available even though the register specifying the cell has been measured.

## Fitting a merge into one report

Use the [one-shot state merging bound](../references/README.md#merging) of Horodecki, Oppenheim and Winter, Proposition 4. For a pure state with reference dimension $`K`$ and receiver purity at most $`1/D`$, embed the helper support in dimension $`NL`$, with

```math
N=2^{\lfloor nR\rfloor},\qquad L=\lceil d/N\rceil .
```

This is local zero padding. The rank-$`L`$ projective measurement has exactly $`N`$ outcomes and zero remainder. The proposition bounds the decoupling error by

```math
2\sqrt{LK/D}+2/N,\qquad
\frac{LK}{D}\le\frac{K}{D}+\frac{dK}{ND}.
```

Its purification step gives merging error at most twice the square root of that decoupling bound. The helper retains a subsystem of size $`L`$ that may be discarded. There is no initial entangled pair. The receiver, given the outcome, locally reconstructs the joint output and can invert the conditional encoding isometry. This inverse exists because the cell projection had input-independent probability and its path images are orthogonal. Thus vanishing merging error implies vanishing Bell infidelity.

The first ratio on the right tends to zero exponentially on typical cells because $`q\lt u+s`$. In the second, the multiplicity cancels exactly, leaving $`2^{k+e-b-\lfloor nR\rfloor}`$, exponentially small because $`R\gt q+v-u`$. Take rank and information tolerances smaller than both fixed margins. The resulting estimates hold uniformly over all cells satisfying those tolerances. On the rest use a default message and any output, paying their full vanishing probability.

Both parties have the cell anyway. They reuse the **same** alphabet with different predetermined measurement and recovery maps in different cells. Composing the helper's projections and coarse-graining equal report values gives one POVM. No list of cells, success flag or code choice uses extra communication. This establishes achievability for general records without assuming that they are repeated independently.

## What the fractions mean

At loss $`3/4`$, take the limiting split of one raw input per four linearly encoded positions. The payload tends to $`1/5+(4/5)(1/4)=2/5`$. The helper rank exponent tends to $`7/20`$, so the report costs $`2/5+7/20-1/4=1/2`$ bit per use. Pair counts leave $`3/16`$ bit of uncertainty per site, exceeding the required $`2/5-1/4=3/20`$. Approach this split from smaller raw fractions to obtain strict message slack. The merge acts across the whole block. Treating the two segments as independently successful transmissions would miss the shared path resource.

This is an existence proof for collective processing. The binary embedding and sign correction are explicit operations. Neither a small detector circuit for the general merge nor efficient enumeration of an arbitrary record's cells is assumed or established.
