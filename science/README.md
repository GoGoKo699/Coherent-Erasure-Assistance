# Coherent assistance for an erasure channel

A position flag has two roles. It tells a decoder where the data went, and it can be one half of a coherent superposition of routes. Keeping a classical copy gives the first benefit while potentially destroying the second.

| Question | Argument |
|---|---|
| What can a detector preserve? | [Physical example, model and capacity](model.md) define the irreversible record and the allowed classical report. |
| What limits every possible code? | [Converse](converse.md) derives the communication cost from subset entropies and the record cost from the dimension available to the receiver. |
| How can both limits be reached at once? | [Construction](coding.md) uses linear encodings, phase correction and conditional state merging with a single message alphabet. |
| Can we treat each pair as an effective carrier? | [Finite pairs](pairs.md) proves a single-pair obstruction and a bounded remainder on the many-pair payload with strict report slack. |
| Can a fully logged channel still benefit from joint assistance? | [Fano protocol](fano.md) keeps Bell pairs from coherent recovery and uses them on a different block. |
| What is inherited? | [Related results and sources](../references/README.md) distinguish the assistance models and identify the coding ingredients. |

The main distinction is between two operations at different times. The irreversible record determines which alternative routes can still interfere. The helper's later report tells the decoder which operation to apply. A finer first record cannot be undone by sending a longer second message. Conversely, keeping more paths coherent can be useless if the message is already the limiting resource.

The independent-site claims concern a specified coherent extension of independent qubit loss. A laboratory that has already left an environmental trace of each position would need the full-position model, even if it deletes the detector's classical file. The results do not equate arbitrary partially distinguishing environments with a deterministic partition, or collective capacity with an efficient detector.

[Project](../README.md) · [Study route](../learning/README.md) · [Checks](../verification/README.md)
