# Checking the erasure calculations

Run the [tests](test_erasure.py) from the repository root with Python 3.10 or newer. Only the standard library is required.

```sh
python3 -B -m unittest discover -s verification -v
```

| Check | What to expect |
| --- | --- |
| [Loss records](../science/model.md) | Condition on one loss among two zero inputs. The probability of two plus outcomes in the path bases is 1/2 with a count record and 1/4 with position records. The receiver's initial marginal stays the same. |
| [Conditional spectra](../science/coding.md) | Enumerate all 64 masks for a six-site binary encoder. After grouping by pair counts and projected ranks, trace out each side and the reference explicitly. Each marginal is flat on the predicted support. |
| [Fourier correction](../science/coding.md) | For each decodable mask of a five-site example, sum the corrected Bell overlap probabilities over every helper outcome. The sum is one using at most two report bits. |
| [Rate example](../science/converse.md) | At loss 3/4 and report rate 1/2, the limiting construction and the message bound meet at 2/5 qubit per use. |
| [Pair dimensions](../science/pairs.md) | Group all 256 masks of four pairs. For each integer payload from zero to eight qubits the dimension bound agrees with the binomial calculation. |
| [Variable records](../science/model.md) | A log chosen by the first loss bit has positive mean conditional entropy per site while a quarter of the probability stays at zero conditional surprisal. |

The [Fano checks](test_fano.py) enumerate the seven lines. They test cubing against the rank-deficient uncubed map, compress all 16 physical X outcomes to eight phase labels, and generate the Steane words from line differences to check the Bell factors. For four teleports they check the signed action on every basis vector in every one of 256 branches. The factors compose independently of the mask.

The checks use exact integer and rational arithmetic except for the mean entropy comparison, which uses 12 decimal places. The finite examples test the proof ingredients. The asymptotic statements rely on the coding and converse arguments.
