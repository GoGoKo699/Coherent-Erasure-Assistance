# What survives a loss record?

[Science guide](README.md) · [Converse](converse.md) · [Construction](coding.md)

A lost carrier goes to a helper. A surviving carrier goes to the receiver. Each party can tell the two alternatives apart. That does not mean anyone has yet recorded the answer. If the routing was coherent, the parties can use the two paths together.

Send two known zeroes and condition on exactly one loss. With a dot marking an empty slot, the state in receiver–helper order is

```math
\frac{|0\cdot\rangle|\cdot 0\rangle
     +|\cdot 0\rangle|0\cdot\rangle}{\sqrt 2}.
```

This is a Bell pair in two path bases. Copying the lost position to an inaccessible memory destroys the off-diagonal terms. Copying just the count leaves the state intact. Measuring both path qubits in the X basis gives two plus signs with probability one half before position logging and one quarter after it. Each party alone sees a fair choice in either case. For an unknown payload the paths also carry the data, so counting these Bell pairs alone would not prove a communication rate.

## Experiment

Each use applies the isometry

```math
V|\psi\rangle=\sqrt{u}\,|\psi\rangle_B|\perp\rangle_E
+\sqrt{p}\,|\perp\rangle_B|\psi\rangle_E,
\qquad u=1-p.
```

Each output has a qubit subspace and an orthogonal flag. A one in mask $`m`$ means the corresponding qubit went to the helper $`E`$. Write $`V_m`$ for the isometry routing a block according to this mask. The physical extension is

```math
|\psi\rangle\longmapsto
\sum_m\sqrt{P(m)}\,V_m|\psi\rangle_{BE}
                  |g_n(m)\rangle_J,
\qquad P(m)=p^{|m|}u^{n-|m|}.
```

Distinct labels in the inaccessible register $`J`$ are orthogonal. The deterministic functions $`g_n`$ and the fixed probability $`p`$ are known. Tracing out $`J`$ removes coherence only between labels. The classical variables $`M,Z=g_n(M)`$ describe the path weights, even if the fine mask is never measured. Each party can project onto a label locally, with identical answers. Tracing out the helper always gives the same ordinary flagged erasure channel at $`B`$.

The sender encodes half of a maximally entangled state of dimension $`K`$ into the $`n`$ inputs. Denote the untouched half by $`A`$. The helper makes an arbitrary joint measurement with at most $`N=2^{\lfloor nR\rfloor}`$ reported values. The receiver decodes its outputs and that one classical message. Local processing, storage and phase control are unrestricted. There is no other communication, preshared entanglement, sender knowledge of the realized mask or selection of successful trials.

Write $`F`$ for the final overlap with the original maximally entangled state, averaged over **all** outcomes. Capacity is the supremum of achievable lower limits of $`(\log_2 K)/n`$ with $`F\to1`$. All information quantities use bits. Rates count supplied carriers. The report bound applies even on rare outcomes.

## Capacity theorem

Let the residual information per carrier be

```math
H_n=-\frac1n\log_2 P(M\mid Z),\qquad
s=\sup\{a:\Pr[H_n\lt a]\to0\}.
```

The conditional probability is evaluated at the realized mask and label. This lower limit in probability detects deficiencies of positive probability even along a subsequence. It lies between zero and the binary entropy $`h_2(p)`$, since conditioning on a function of the mask increases the probability of the realized mask weakly and the unconditional information density concentrates.

**For every sequence of deterministic records** the capacity in qubits per use is

```math
Q=\min\{1,\ u+s,\ C(p,R)\},
```

```math
C(p,R)=
\begin{cases}
1-2p+R & p\le 1/2,\\
\min\{R,\ (pR+(2p-1)u)/(3p-1)\} & p\gt 1/2 .
\end{cases}
```

Equivalently, subject to the input and record bounds, the least asymptotic classical rate for payload $`q`$ is

```math
r_p(q)=
\begin{cases}
\max\{0,q+2p-1\} & p\le 1/2,\\
q+\dfrac{2p-1}{p}\max\{0,q-u\} & p\gt 1/2 .
\end{cases}
```

These are closed rate boundaries. At zero loss all inputs arrive. At certain loss classical assistance alone cannot convey entanglement. The [upper bounds](converse.md) apply to general encoders. The [construction](coding.md) approaches the boundaries from below, including at zero report rate.

## Which records cost capacity?

For a repeated function on independent blocks of length $`b`$, the law of large numbers gives $`s=H(M^b\mid g_b(M^b))/b`$. A bounded leftover block has no effect. One total count over the entire transmission costs a vanishing rate in probability, because it takes at most $`n+1`$ values. The [refinement argument](coding.md#keeping-paths-coherent) makes this precise.

| Irreversible record | Residual rate | Receiver bound before the input cap |
|---|---:|---:|
| None or one total count | $`h_2(p)`$ | $`u+h_2(p)`$ |
| Count in each pair | $`pu`$ | $`1-p^2`$ |
| Every position | 0 | $`u`$ |

A pair with one loss has two equiprobable paths and occurs with probability $`2pu`$. Thus only one bit per such pair contributes to the residual rate. For $`p=3/4`$ and $`R=1/2`$ the pair bound is $`7/16`$ while the report bound is $`2/5`$. Keeping more path coherence cannot help at this budget. Logging all positions lowers capacity to $`1/4`$. Raising the report rate beyond $`9/16`$ makes the pair bound strictly active. The [finite block result](pairs.md) describes fluctuations in this regime.

**Why a mean can fail.** Let the first bit decide the logging rule. If it is zero, copy the whole mask. Otherwise emit a single special symbol. The mean residual information per site tends to $`p h_2(p)`$, but with probability $`u`$ no uncertainty remains. Hence $`s=0`$ for interior loss probabilities. At the example parameters, using the mean would incorrectly predict $`2/5`$ instead of $`1/4`$. One cannot discard the fully logged trials.
