# From a lost qubit to a capacity theorem

Use the [30 milestones](milestones.md) as a map. The independent-erasure route follows Mark M. Wilde, [*From Classical to Quantum Shannon Theory*, arXiv:1106.1445v8](https://arxiv.org/abs/1106.1445v8), revised 14 July 2019. Page links below target that draft. It supplies the channel, the entropy language and the baseline. The joint report and record theorem is developed in this repository.

## 1 · Read the two outputs together

**M01–M05.** Start at [§3.8, p. 115](https://arxiv.org/pdf/1106.1445v8#page=115) and [Exercise 5.2.6, p. 193](https://arxiv.org/pdf/1106.1445v8#page=193). Wilde's input A becomes our physical input X. We keep A for the untouched reference. His erasure probability ε is our p, and his erasure vector e is our empty slot. The environment E becomes a laboratory that can help.

Imagine two empty boxes, one at each laboratory. Put a known qubit in one or the other coherently. Reading either local occupancy answers where it went. Yet reading the sum of two loss indicators need not answer which of two qubits moved. In the [two-use example](../science/model.md) the one-loss sector has exactly two arrangements. Add their amplitudes before squaring for the joint plus outcome. A permanent position copy instead makes the two contributions orthogonal. The joint probability falls from one half to one quarter, while either local outcome remains fair.

## 2 · Price a message

**M06–M17.** Read [§§11.5–11.7, pp. 332–339](https://arxiv.org/pdf/1106.1445v8#page=332) and [Proposition 24.7.1, p. 677](https://arxiv.org/pdf/1106.1445v8#page=677). Wilde's quantum entropy H is written S here. For a Bell input on one carrier, the receiver's entropy is the binary mask entropy plus u. The joint entropy with the reference is the same mask entropy plus p. The difference is one minus twice the loss probability.

At high loss that number is negative. A code changes which input subsets carry entropy. Exercise 11.7.7 gives the inequality that makes average subset entropy concave. In the [message proof](../science/converse.md#the-message-bound), draw a chord from subset fraction u to one. The value at p cannot fall below that chord. This is why a payload larger than u requires a steeper report budget.

Now consider the other restriction. A branch confined to two receiver basis states can pass a four-dimensional Bell test with probability at most one half. A message can tell the receiver which recovery to perform, but it cannot create additional Schmidt rank on that branch. The [record proof](../science/converse.md#the-record-bound) applies this idea to coherent sums without reading every path.

## 3 · Recover amplitudes

**M18–M26.** Encode a single qubit as the same basis bit in two slots. With one survivor, the two laboratories jointly hold $`\alpha|00\rangle+\beta|11\rangle`$. A computational-basis measurement at the helper would expose the logical bit. An X measurement gives the receiver the original amplitudes with a known relative sign. One classical bit suffices to undo it.

The [linear code](../science/coding.md#reaching-the-surviving-fraction) repeats the idea for many parity checks. For erased rows encoding x, y and their binary sum, three measurement bits a, b, c reduce to two phase bits, a XOR c and b XOR c. The receiver knows which rows went missing.

To go beyond that strategy, keep paths coherent. Use [§5.1, p. 184](https://arxiv.org/pdf/1106.1445v8#page=184) to recall why a purification can be recovered by acting on the purifying system. The separate [merging theorem](../references/README.md#merging) quantifies how well a measurement can decouple the helper's remaining system from the reference. Check where the number of paths cancels in the communication cost and where it survives in the receiver dimension. These are the two distinct limits.

## 4 · Go from one pair to many

**M27–M30.** With two pairs and one loss in each, four paths times four surviving data basis states give sixteen receiver dimensions. Counting dimensions alone might suggest four perfect logical qubits. Try the [single-pair kernel](../science/pairs.md#a-single-obstruction) before making that inference. Then follow the many-pair proof. Its code accepts small errors and measures only whether a path belongs to a good set, preserving superpositions inside it.

## 5 · Keep the output of a decoder

**M19, M24 and M30.** The common source for the [Fano application](../science/fano.md) is Michael A. Nielsen and Isaac L. Chuang, Quantum Computation and Quantum Information, 10th Anniversary Edition (Cambridge University Press, 2010). Use the [publisher’s contents](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf) for §§1.3.6–7 on Bell states and teleportation, §§10.4–5 on CSS codes, §11.4 on strong subadditivity and §12.4.2 on data processing.

Pick line 1, 2, 3 and outside point 4, using binary labels. On the receiver side XOR the three bits to extract the logical bit. On the helper side XOR the bit at 4 into those at 5 and 6. Track the two shared sums over the eight equal amplitudes. Measuring them in the computational basis would leave shared random bits. Preserving their amplitudes gives two Bell pairs. Compare the cost of using those pairs to teleport data with sending phase labels for the cubing code. Finally apply data processing with a single classical register holding the report. Its entropy budget limits even joint measurements.

[Run the finite checks](../verification/README.md) · [Return to the results](../README.md)
