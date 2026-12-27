# How many qubits fit in a finite block?

[Capacity theorem](model.md) · [One-shot merge](coding.md#fitting-a-merge-into-one-report) · [Prior results](../references/README.md)

Suppose an irreversible log gives the loss count in each disjoint pair. When the report has slack, the first-order answer is $`1-p^2`$ qubits per site. It looks as if every pair with at least one survivor carried two perfect qubits. Even the fluctuations follow that rule, although a single pair cannot do this.

## A single obstruction

Given exactly one loss, contract the helper with a rank-one measurement vector having components $`v,w`$ in its two path sectors. For a product input the receiver gets, up to normalization,

```math
|a\rangle|b\rangle\longmapsto
\big(\langle v|b\rangle\,|a\rangle,\,
     \langle w|a\rangle\,|b\rangle\big).
```

Choose unit vectors $`b\perp v`$ and $`a\perp w`$. Every such map has a kernel. On half of a four-dimensional maximally entangled state, its branch has Schmidt rank at most three, which local decoding cannot raise. Refining any helper effect into rank-one components bounds the conditional Bell overlap by $`3/4`$, even with unlimited reporting for that pair. A unitary change of basis on the full input preserves the rank obstruction. In fact, preprocessing by an arbitrary encoder into those two qubits also leaves every composed Kraus operator of rank at most three.

## Finite block theorem

Fix $`0\lt p\lt1`$, even $`n`$, and allowed Bell infidelity $`0\lt\varepsilon\lt1`$. Put $`a=1-p^2`$. Require a fixed classical rate **strictly above** the threshold

```math
R_* = r_p(a)=
\begin{cases}
2p-p^2 & p\le 1/2,\\
3p(1-p)&p\gt1/2 .
\end{cases}
```

With $`K_*`$ the largest logical dimension satisfying that error criterion and $`\Phi`$ the standard normal distribution function,

```math
\log_2 K_*
=na+\sqrt{2na(1-a)}\,\Phi^{-1}(\varepsilon)+O(1).
```

The bounded remainder may depend on the fixed parameters. The statement includes neither a uniform limit as the report slack vanishes nor a second-order assertion at the half-bit example of the [model](model.md).

### Counting the receiver dimensions

Let $`J`$ count pairs with at least one survivor. Then $`J`$ is binomial with $`n/2`$ trials and success probability $`a`$. Given the complete vector of pair counts, let $`l`$ pairs have exactly one loss. There are $`2^l`$ equiprobable paths, each with $`2J-l`$ surviving qubits. The receiver support has ambient dimension $`2^{2J}`$. With $`k=\log_2 K`$, the [Schmidt number bound](converse.md#the-record-bound) gives

```math
F\le \mathbb E\min\{1,2^{2J-k}\}
\le \Pr[2J\ge k]+O(n^{-1/2}).
```

The largest binomial atom is $`O(n^{-1/2})`$ by Stirling's formula. Sum the geometric weights below the cutoff. This argument works for arbitrary codes.

### A code that retains almost the entire support

Consider integer $`k=na+O(\sqrt n)`$ and $`K=2^k`$. We construct a fixed encoder and a set of good masks of probability $`1-\exp(-\Omega(n))`$. On good masks the receiver marginal fills its entire survivor space uniformly. The helper rank per mask is at most $`2^{ne_0}`$ for a constant $`e_0`$ satisfying $`a+e_0-u\lt R`$.

Use the binary embedding from the [coding proof](coding.md). If $`p\le1/2`$, take a single random matrix of size $`n`$ by $`k`$. Since $`a\gt u`$, the survivor restriction has full **row** rank with exponentially high probability. The number of erased rows is at most $`n(p+\eta)`$ except with exponentially small probability. Choose $`e_0=p+\eta`$ for sufficiently small fixed $`\eta\gt0`$.

If $`p\gt1/2`$, use a raw fraction $`\lambda=u-\delta`$ with sufficiently small fixed $`\delta\gt0`$, rounding down its size. Put the remaining logical bits in a random binary embedding on the other sites. Its limiting rate is

```math
\frac{a-\lambda}{1-\lambda}\gt u.
```

The strict inequality follows from $`a=u+pu`$. The receiver again has full row rank except on exponentially rare masks. The helper has at most the number of erased raw sites plus all coded logical bits in its rank exponent. We can take

```math
e_0=\lambda p+a-\lambda+\eta,\qquad
a+e_0-u=3pu+u\delta+\eta\lt R.
```

In both cases use concentration of independent counts and the full-row-rank bound in the coding proof. The full encoder has full column rank with exponentially high probability too. Averaging fixes one injective matrix with exponentially small bad-mask mass. Take the margins fixed before sending $`n`$ to infinity.

### Keeping the fluctuations

Measure only the good-mask predicate within each logged value $`z`$. Subdividing by all ranks, as in the first-order proof, could waste a logarithmic number of qubits. Let $`t_z`$ be the good fraction. If $`t_z\lt1/2`$, allow failure for the whole label. Such labels have exponentially small total probability by Markov's inequality. Otherwise, conditional on the good projection, the receiver is flat on dimension $`D=t_z 2^{2J}`$. The helper support dimension satisfies $`d\le t_z2^l2^{ne_0}`$. Shrink the good set at the outset to require $`2J-l\ge n(u-\eta')`$ for a small fixed positive $`\eta'`$ within the report slack. This also costs exponentially little.

Use the same padded merge on the good branch. The helper state need not be flat. The two controlling ratios are

```math
\frac{K}{D}\le 2^{1+k-2J},\qquad
\frac{dK}{ND}\le
2^{k+ne_0-\lfloor nR\rfloor-n(u-\eta')}.
```

The second is exponentially small. Thus on $`2J\ge k`$ the conditional infidelity is bounded by a constant times $`2^{-(2J-k)/4}`$ plus an exponentially small term. The two parties know the predicate locally. Failure can reuse a message and is charged in full. Averaging the geometric error against the binomial atom bound proves

```math
F\ge\Pr[2J\ge k]-O(n^{-1/2}).
```

Finally the Berry–Esseen bound for this fixed Bernoulli law approximates the tail by a normal tail with uniform error $`O(n^{-1/2})`$, including lattice rounding. The normal density at the fixed quantile is positive. Moving the displayed payload prediction by a sufficiently large constant in either direction dominates all these probability errors. The converse is monotone in $`k`$ and the lower construction allows integer rounding. This proves the claimed bounded remainder.
