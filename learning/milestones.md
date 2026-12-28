# Thirty milestones for coherent erasure assistance

The first ten build the experiment from individual paths and entropies. The next twenty connect two upper bounds to a single code, then ask how much of the result remains at finite length. The larger second part gives the construction and the finite-error argument separate room.

Section numbers refer to [Wilde, version 8](https://arxiv.org/abs/1106.1445v8). Each entry names its prerequisites and links to the argument that uses it.

## Background and preliminaries

### M01 · Where does an erased qubit go?

Start with [the routing map](../science/model.md#experiment). Use §4.7.6 and Exercise 5.2.6 to distinguish an empty slot from a qubit in the zero state. This makes the paths distinguishable at both outputs.

### M02 · What can a local observer see?

After M01, trace out one party in the [two-path example](../science/model.md). Explain why orthogonal flags remove cross terms locally even when the joint state is pure. Use §5.2.

### M03 · When is a flag a permanent record?

After M02, follow the extra register in [the extension](../science/model.md#experiment). Use §§5.3–5.4 to explain why copying the total count and copying every position erase different matrix elements.

### M04 · Why test a Bell pair?

After M01, use purification in §5.1 to connect [the overlap criterion](../science/model.md#experiment) to preservation of superpositions. Identify the untouched system that prevents a classical imitation of the task.

### M05 · What can a support dimension rule out?

After M04, apply §3.8 to a low-rank pure branch. See how a [Schmidt rank bound](../science/converse.md#the-record-bound) survives local operations, mixing and discarded subsystems.

### M06 · Why do complementary entropies appear?

After M02 and M04, use §§3.8 and 11.2 to identify the entropy of a reference plus survivors with that of the missing inputs on each [fixed path](../science/converse.md#the-message-bound).

### M07 · How does a message change coherent information?

After M06, expand the conditional entropies using §§11.4–11.7. Account for the [gain from a classical register](../science/converse.md#the-message-bound) and explain why its alphabet matters.

### M08 · How do two subsets constrain each other?

After M06, translate Exercise 11.7.7 into the effect of adding two sites to a random subset. Connect diminishing conditional entropy to [concavity](../science/converse.md#the-message-bound).

### M09 · What happens with a silent helper?

After M07–M08, use Proposition 24.7.1 to explain the half-loss boundary. Relate the [unassisted rate](../science/coding.md#reaching-the-surviving-fraction) to simulation of one output by the other.

### M10 · Which resources are actually available?

Combine M03–M05 and M09 to reconstruct [the experiment](../science/model.md#experiment) from scratch. Locate the irreversible log, the coherent outputs, the one paid message and the fidelity test in their time order.

## Narrative and innovation

### M11 · What information remains inside a label?

From M10, compare masks compatible with one observed count. Connect their conditional probabilities to the [residual information rate](../science/model.md#capacity-theorem).

### M12 · How can a positive average be useless?

From M11, compute the chance of seeing a completely recorded mask in the [first-bit example](../science/model.md#which-records-cost-capacity). Explain why reliability depends on the lower tail.

### M13 · Could a discarded encoder system help?

From M04 and M10, follow the [pure component argument](../science/converse.md#the-message-bound). Explain why the selected branch has nearly maximal reference entropy even when the encoder is a channel.

### M14 · Where do the flag entropies go?

From M06, M07 and M13, subtract the two receiver entropies in the [coherent information calculation](../science/converse.md#the-message-bound). Identify which mask terms cancel and which depend on the code.

### M15 · Why does the cost bend above half loss?

From M08, M09 and M14, compare the two slopes of the [subset entropy function](../science/converse.md#the-message-bound). Explain the extra cost when the payload exceeds the expected surviving fraction.

### M16 · How much space belongs to unlikely routes?

From M05 and M11, sum the receiver dimensions in a fixed label. Connect the [weighted dimension test](../science/converse.md#the-record-bound) to the conditional probability of each path.

### M17 · Can interference evade the dimension test?

From M12 and M16, bound the norm of the sum of the two projected vectors. Explain why the [finite inequality](../science/converse.md#the-record-bound) does not require a physical measurement of the bad paths.

### M18 · Why does a classical code preserve amplitudes?

From M04 and M10, follow a basis index through the [binary embedding](../science/coding.md#reaching-the-surviving-fraction). Distinguish a reversible basis transformation from a measurement of the logical input.

### M19 · What does the helper have to say?

From M18, propagate a complementary-basis outcome through the erased rows. Explain why a [short phase label](../science/coding.md#reaching-the-surviving-fraction) can replace a longer raw outcome. For the [Fano benchmark](../science/fano.md#a-three-block-benchmark), check why four lost sites require only three bits.

### M20 · Which rates are possible after full logging?

From M09, M15, M17 and M19, match [time sharing](../science/coding.md#reaching-the-surviving-fraction) to the report cost up to the surviving fraction. Include atypical masks in the error.

### M21 · Where can extra qubits enter?

From M20, solve for the raw fraction in the [two-part encoder](../science/coding.md#keeping-paths-coherent). Relate the projected ranks of both parts to the extra report cost.

### M22 · What can both parties measure safely?

From M03 and M21, identify three shared refinements in the [cell construction](../science/coding.md#keeping-paths-coherent). Bound their information cost in probability even for irregular logs.

### M23 · Why do cell sizes multiply both ranks?

From M02, M18 and M22, trace out the opposite flags and the reference. Derive the [two flat spectra](../science/coding.md#keeping-paths-coherent) by counting code images and orthogonal paths.

### M24 · How does a joint measurement move quantum data?

From M06 and M23, identify the reference, sender and receiver in the [one-shot merging estimate](../references/README.md#merging). Explain how decoupling allows the receiver to reconstruct the state. Compare this with [four explicit teleports](../science/fano.md#an-exact-eight-block-protocol) and identify the source of each Bell pair.

### M25 · How can every cell use one alphabet?

From M22–M24, choose the local padding and measurement rank in the [merge](../science/coding.md#fitting-a-merge-into-one-report). Track the two error terms and explain why no label transmission is needed.

### M26 · Do the bounds meet together?

From M15, M17, M20 and M25, derive the [capacity theorem](../science/model.md#capacity-theorem) by taking strict margins first. Explain why both constraints hold for the same encoder.

### M27 · When can the detector stop preserving detail?

From M26, compare [three logging rules](../science/model.md#which-records-cost-capacity) at 75% loss. Identify the report budget at which the pair record first limits the rate.

### M28 · Is a partly lost pair a perfect carrier?

From M05 and M27, find a product vector in the kernel of each [one-loss contraction](../science/pairs.md#a-single-obstruction). Reconcile the four-dimensional receiver support with imperfect recovery.

### M29 · Why keep a single good-mask predicate?

From M23–M25 and M28, follow the [finite block encoder](../science/pairs.md#a-code-that-retains-almost-the-entire-support). Explain how rate slack buys full row rank and avoids a loss from splitting into too many cells.

### M30 · What survives at finite error?

From M26 and M29, combine the two [binomial bounds](../science/pairs.md#keeping-the-fluctuations). Derive the factor of two in the variance, interpret the bounded remainder and identify why the result leaves the critical report budget open. Finally use M19 and M24 to separate the roles of mask coherence and coding in the [logged Fano channel](../science/fano.md). Explain why exact recovery at 7/4 and a general ceiling of 9/5 leave different questions for CSS and arbitrary encoders.
