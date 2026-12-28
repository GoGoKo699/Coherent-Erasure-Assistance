# Four lost qubits, eight report bits

[Model](model.md) · [Message bound](converse.md#the-message-bound) · [Exact checks](../verification/test_fano.py)

**What can a decoder keep after recovering a logical qubit?** A coherent Steane decoder leaves two Bell pairs shared with the helper. Two such blocks cover the entanglement cost of teleporting an entire four-qubit complement from another block. The classical report is the scarce resource.

## A different loss law

In each seven-qubit block label the sites by the nonzero binary triples. A uniform Fano line $`\{x,y,x+y\}`$ reaches the receiver and its four other sites reach the helper. The line is classical and known to both laboratories. There is no interference between masks. Draw fresh independent lines for $`m`$ blocks. The sender knows only the law. The helper makes one joint measurement with at most $`2^m`$ messages, with no other communication, feedback, prior entanglement or selection of trials. The receiver decodes using the message and flags. Measure rate in logical qubits per **seven-qubit block**, requiring average entanglement fidelity to approach one.

This changes the independent-site law of the [original theorem](model.md#capacity-theorem). The ordinary [uniform-line channel](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/9cc985be46cdae755ef06df77a0c37b568a7bbc6/science/geometry-and-loss.md#2-uniform-line-channel-exact-capacity-one) carries exactly one qubit without help. With this report budget we get

```math
\frac74\le Q_{\mathrm{Fano}}\le\frac95.
```

The lower bound is exact on eight blocks. It is optimal among isometries onto CSS code spaces, including checks that couple blocks. The unrestricted capacity remains open.

## A three-block benchmark

Identify the sites with the nonzero elements of $`\mathrm{GF}(8)`$ in a fixed binary basis. Map a three-bit basis label $`u`$ to the seven bits $`u\cdot x^3`$, using binary dot products with the coordinates of the cubes. Extend linearly on amplitudes. Cubing permutes the seven sites since 3 and 7 are coprime. Three distinct nonzero binary columns are dependent only if their sum vanishes. On each line,

```math
x^3+y^3+(x+y)^3=xy(x+y)\ne0.
```

The receiver can therefore invert its three coordinates. The four remaining columns also span three dimensions, since a binary plane contains only three nonzero vectors. The helper can reversibly reduce its four bits to $`(u,0)`$ and measure the three active qubits in the X basis. Outcome $`w`$ contributes the phase $`(-1)^{w\cdot u}`$ and needs three bits. Applying the indicated Z corrections preserves an arbitrary reference. This is the [binary phase correction](coding.md#reaching-the-surviving-fraction) for a fixed small code. Use one such block and two unassisted Steane blocks to transmit five qubits with three report bits.

## Extract the Bell pairs

The seven-site [plane encoder](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/9cc985be46cdae755ef06df77a0c37b568a7bbc6/science/geometry-and-loss.md#pure-encoder-and-complete-stabilizer) is the Steane code. Its simplex subspace consists of evaluations of binary linear forms $`f`$ on the seven sites. Indeed the indicator of a line is one plus the nonzero form with that kernel, and line differences span all the forms. For a logical basis bit $`j`$, prepare the uniform superposition of the eight words $`(j+f(p))_{p\ne0}`$.

Choose an ordered basis $`x,y,z`$ from the logged line and one outside site by a fixed rule. Write $`s=f(x), t=f(y), v=f(z)`$ and $`w=j+v`$. The labs receive the following words.

| Laboratory | Site order | Word |
|---|---|---|
| Receiver | $`x,y,x+y`$ | $`j+s,j+t,j+s+t`$ |
| Helper | $`z,z+x,z+y,z+x+y`$ | $`w,w+s,w+t,w+s+t`$ |

At the receiver take the parity to obtain $`j`$ and subtract it from the first two bits to obtain $`s,t`$. At the helper subtract the first bit from the next two and take the parity of all four as a check bit. These are invertible local changes of basis with outputs $`(j,s,t)`$ and $`(s,t,w,0)`$. The sum over $`v`$ is a uniform sum over $`w`$ for either $`j`$. Hence the output factors as

```math
|j\rangle_B\otimes|\Phi^+\rangle_{BE}^{\otimes 2}
\otimes |+\rangle_E\otimes|0\rangle_E .
```

The ancillary state is independent of the logical bit, including its relative phase. The identity holds by linearity for inputs entangled with every other block. Measuring or discarding the two syndrome qubits too soon would waste this resource.

## An exact eight-block protocol

1. Fix seven Steane blocks and one block of seven uncoded qubits before the masks are drawn. The receiver recovers seven encoded qubits and retains three uncoded qubits.
2. Use the two Bell pairs from each of the first two Steane blocks. Pair the four missing uncoded qubits in increasing site order with the helper halves. The helper measures each pair in the Bell basis.
3. Send all four two-bit outcomes as **one of 256 messages**. The receiver applies the four teleportation corrections and restores the site order. Both parties already know the order from their flags.

The local basis changes and Bell measurements are a single mask-controlled helper POVM. The receiver's basis changes commute with the helper operations and may wait for the message. The ten unused Bell pairs can be discarded. There is no initial entanglement supply. Every mask and every measurement outcome works.

Thus fourteen logical qubits traverse eight blocks using eight bits. For any length use the protocol on complete groups and Steane encoding on the remainder. The gain over time sharing is $`7/4-5/3=1/12`$ qubit per block. The extra five Steane blocks in each group pay for report bits even though their Bell pairs are unnecessary.

## Why the rate cannot exceed 9/5

For a pure reference and encoded input let $`h`$ be the entropy of all physical inputs and $`b,e`$ the mean entropies of all received and all complementary sites, respectively, conditional on the mask. These are joint entropies in bits. For reliable payload $`k`$, the [message argument](converse.md#the-message-bound) gives $`h=k+o(m)`$ and $`k\le b-e+m+o(m)`$. It also allows selection of a pure component for a general encoder in the converse.

The [Fano entropy proof and CSS bound](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/main/science/fano-assistance.md) group corresponding sites into seven columns after independent random line-preserving relabelings. Strong subadditivity and weak monotonicity give $`h+4(b-e)\le5m`$, hence $`5k\le9m+o(m)`$. For CSS checks a binary projection-rank inequality improves the first bound to $`h+3(b-e)\le4m`$. This yields $`4k\le7m+o(m)`$. The available proof of that improvement depends on the separate binary X and Z checks.

Correlated Erasure Capacity supplies the geometry and owns the two entropy bounds. The helper model and the exact protocol are developed here. The [study guide](../learning/README.md) connects the argument to standard teleportation, coding and entropy results.
