# Coherent erasure assistance

**How much quantum information is lost when a detector records exactly which qubits disappeared?**

Suppose each qubit has a 75% chance of going to a helper instead of the receiver. The helper can measure the lost outputs jointly and send half a classical bit per input qubit. There is no preshared entanglement. The receiver can already tell which slots are empty.

| Permanent record made before the helper acts | Quantum capacity per input qubit |
|---|---:|
| Every lost position | 1/4 |
| Number lost in each pair | **2/5** |
| No permanent record | **2/5** |

Recording only counts preserves **60% more quantum data** than logging every position at this budget. In a pair that loses one qubit, the two possible routes can still interfere. An inaccessible copy of the position destroys that resource, even if nobody reads the copy.

## The result

For independent qubit erasures with survival probability $`u`$, let $`s`$ be the lower limit in probability of the remaining information per site about the loss mask given the permanent record. The [capacity theorem](science/model.md#capacity-theorem) separates the input size, the receiver's available space and the classical report budget.

```math
Q=\min\{1,\ u+s,\ C(p,R)\}.
```

Here $`p=1-u`$ is the loss probability and $`R`$ is the number of report bits per use. The [message bound](science/converse.md#the-message-bound) gives $`C(p,R)`$. The [matching code](science/coding.md) combines a reversible binary encoding with a joint measurement that transfers quantum information to the receiver. Both parties can identify the same set of possible paths and reuse one message alphabet. Every trial counts.

With **pair counts** and sufficient report slack, the [finite block theorem](science/pairs.md) determines the payload at fixed error to within a bounded number of qubits. Twice the number of pairs with a survivor sets the cutoff. A single partly lost pair still cannot transmit two arbitrary qubits perfectly.

## What if losses follow a Fano line?

With three of seven sites delivered along a random line, a helper can use eight report bits across eight blocks to transmit **14 logical qubits exactly**. Coherent Steane decoding produces the Bell pairs needed to teleport four lost qubits. The [protocol and time-sharing comparison](science/fano.md) use the line geometry of [Correlated Erasure Capacity](https://github.com/GoGoKo699/Correlated-Erasure-Capacity). Its [entropy bounds](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/main/science/fano-assistance.md) put the unrestricted rate between 7/4 and 9/5 qubits per block and prove 7/4 optimal for CSS subspace codes. Both labs know all positions in this separate correlated model.

## Read and reproduce

- [Scientific account](science/README.md) covers the model, both proofs and limitations.
- [Related work](references/README.md) identifies the inherited capacity and state merging results.
- [Study guide](learning/README.md) connects Wilde's textbook to the [30 milestones](learning/milestones.md).
- [Verification](verification/README.md) explains the finite checks. Run them with Python 3.10 or newer and the standard library.

```sh
python3 -B -m unittest discover -s verification -v
```

The independent-erasure model requires coherent access to the routed outputs before the stated logging operation. Deleting a classical file after irreversible position detection cannot restore the coherence. The general collective measurement has no claimed efficient circuit implementation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
