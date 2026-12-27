# Two limits on assisted transmission

[Experiment and theorem](model.md) · [Matching codes](coding.md)

The report can add only so much information to the receiver. Even with an unlimited report the receiver needs physical degrees of freedom in which to hold entanglement. These constraints have different proofs.

## The message bound

Consider a sequence with Bell overlap tending to one. Put $`k=\log_2 K`$ and $`q=k/n`$ at each length. The input dimension already gives $`F\le 2^n/K`$ by Schmidt number across the reference cut. Indeed a pure state of Schmidt rank at most $`d`$ has squared overlap at most $`d/K`$ by Cauchy–Schwarz, and the bound extends to mixtures and local operations. Thus $`k\le n+o(1)`$.

A general encoding may discard a system. Decompose the encoded state on the reference $`A`$ and physical inputs $`X^n`$ into pure states. With the same subsequent operations, some component has Bell overlap at least the average by linearity. Use that component only for the upper bound. Its reference marginal is close to maximally mixed by trace distance contraction. Entropy continuity in dimension $`K`$ gives $`S(A)=k+o(n)`$. The decoded joint entropy is $`o(n)`$ and its receiver entropy is $`k+o(n)`$ by the same argument.

For the selected pure input define

```math
f(x)=\frac{1}{n}\,\mathbb E\, S(X_T),
```

where each index lies in $`T`$ independently with probability $`x`$. The empty set has entropy zero. Then $`f(1)=q+o(1)`$ and $`f(x)\le x`$. The function is concave. To see this, first give each index its own inclusion probability. The expectation is affine in each. Its mixed second derivative for two distinct indices is the expectation over the remaining set $`T`$ of

```math
\frac{S(X_{Tij})+S(X_T)-S(X_{Ti})-S(X_{Tj})}{n}\le 0
```

by strong subadditivity, with appended letters denoting union. Sum over ordered distinct indices on the diagonal. Concavity does not require entropy to increase under inclusion.

Before the report, the receiver has the usual erasure output. Its orthogonal masks have the same Shannon term in both entropies, and conditional purity exchanges the reference plus survivors with the erased inputs. Hence, writing coherent information as $`I(A\rangle B)=S(B)-S(AB)`$,

```math
I(A\rangle B)=n[f(u)-f(p)].
```

The unread helper operation leaves this marginal unchanged. Revealing a classical message $`Y`$ increases the quantity by $`I(A:Y\mid B)\le H(Y)\le nR`$. Here $`S(Y\mid AB)\ge0`$ because the register is classical. Data processing under decoding gives

```math
q\le R+f(u)-f(p)+o(1).
```

For $`p\le u`$, couple the smaller subset inside the larger one. Adding a qubit raises entropy by at most one bit, giving $`f(u)-f(p)\le u-p`$.

For $`p\gt u`$, the ordinary erasure output is antidegradable. From the complementary output **of the ordinary channel** keep each available qubit with probability $`u/p`$. This simulates the receiver with its reference. By data processing and purity the receiver coherent information is no greater than its negative. This argument needs only the receiver marginal, even when logging changes the accessible helper. Thus $`f(p)\ge f(u)`$. Concavity between $`u`$ and one also gives

```math
f(p)-f(u)\ge\frac{p-u}{p}[f(1)-f(u)]
\ge\frac{p-u}{p}(q-u)+o(1).
```

Combining both bounds yields exactly $`R\ge r_p(q)+o(1)`$ in the [theorem](model.md#capacity-theorem). In particular, when most carriers are lost, going above the surviving fraction costs more than one additional report bit per qubit.

## The record bound

Write $`b_m=n-|m|`$ for the survivor count and define

```math
W=b_M-\log_2 P(M\mid Z).
```

**Finite bound.** For any code and any $`a\gt0`$,

```math
\sqrt F\le\sqrt{\Pr[W\ge k-a]}+2^{-a/2}.
```

Fix the logged value $`z`$. Split the pure vector coherently into paths below the threshold and the rest, purifying the sender locally if needed. The receiver support of the low part has dimension at most

```math
\sum_{m:\,g_n(m)=z,\ W(m)\lt k-a}2^{b_m}
\le K2^{-a}\sum_{m:\,g_n(m)=z}P(m\mid z)
= K2^{-a}.
```

Here the different paths occupy orthogonal receiver slots. Starting in this support, every branch of local operations and classical communication has Schmidt rank at most its dimension across receiver versus everything else. Tracing out residual systems leaves Schmidt number no larger, by expanding each local trace in a basis. The normalized low part therefore passes the Bell test with probability at most $`2^{-a}`$.

There can still be interference with the high part. Apply the same dilated protocol and final Bell projector to both vectors. Take the triangle inequality for their norms, retaining different logged values in an orthogonal direct sum. The high part contributes at most the square root of its total weight and the low part at most $`2^{-a/2}`$. This proves the finite bound without measuring a fine path.

Finally $`b_M/n\to u`$ in probability. If the lower limit of the rate exceeds $`u+s`$, take $`a=n\delta`$ with a sufficiently small fixed positive $`\delta`$. Along a subsequence the low part has weight bounded away from zero by the definition of $`s`$. The bound excludes $`F\to1`$. It need not force fidelity to vanish for every irregular log.
