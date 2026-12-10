# Generator v4: the early-payment discount clause back in payment terms

**Why.** The v3 tagger read payment terms far better on hand-written set B (7/30 to 20/30, [generator-v3.md](generator-v3.md#results)) but lost 36 of the 300 test documents. Every one has an early-payment discount inside the payment terms ("COD; 2.5% discount if paid within 7 days"). The schema keeps that clause in `payment_terms`, not in `discounts`; v1 and v2 added it to 15% of terms, but v3's terms composer replaced the whole terms block and so dropped it, and the v3 tagger tagged the clause as a document discount.

**What changed.** Style `v4` is v3 with that clause added, on 15% of documents that state payment terms, to whichever form v3 composed (labelled value or bare sentence). The clause is drawn from a random stream of its own (`early:<doc id>`), so v3 output is byte-identical (hash test in `tests/test_generator.py`), and so are v1 and v2.

**It worked when** the v4 students keep set B's payment-term gain and get the test set back to v2's level (tagger 300/300 whole documents), with no large loss elsewhere. Only then is the demo switch on the table, and it stays d's call.

## Training data

`python -m quote_distill.student.data --generator v4` (train n 12,000 seed 7, dev n 1,000 seed 8):

| Split | Kept | Dropped (sharing a hand-written line) | sha256 (first 12) |
|---|---|---|---|
| train | 11,993 | 7 | `210722a75b53` |
| dev | 999 | 1 | `c4d62a91ab38` |

1,470 of the 11,993 training documents carry the clause. Spans align for 11,992/11,993 train and 999/999 dev documents.

## Retraining (free)

Both notebooks default to `GENERATOR = "v4"` and check these hashes. The tagger trains on d's PC (about 25 minutes on the RTX 3050); the generative student on Colab (`notebooks/train_generative.ipynb`, `UPLOAD = True`, about 1.5 hours on a T4). Each uploads to `v4/` in the Hugging Face repo, beside the published folders. Then run the `ood` workflow with `folder` = `v4` and `test_set` on.

## Results

### Tagger (trained 2026-12-10)

Ettin-32M, seed 0, on d's RTX 3050 (526 s), from main `793a1a3`. Data hashes as expected (train `210722a75b53`, dev `c4d62a91ab38`). Dev, whole document exact: 999/999 for both PyTorch and `model.onnx` (payment terms 999/999); the int8 export scored 205/999 and was not published. Published as `v4/tagger/` in the Hugging Face repo (`model.onnx` sha256 `ae1a4de3…`). Scored by `ood` workflow run 48499437441 on the runner's CPU, predictions in [`results/v4`](../results/v4). v2 is the tagger the live demo loads; v3 is in [generator-v3.md](generator-v3.md#results).

| Set | Model | Document fields exact | Line-item F1 | Arithmetic agrees | Whole document exact | Payment terms exact |
|---|---|---|---|---|---|---|
| Set B (30, the blind check) | v2 | 236/330 (71.5%) | 0.542 | 20/30 | 1/30 | 7/30 |
| | v3 | 261/330 (79.1%) | 0.580 | 21/30 | 2/30 | 20/30 |
| | **v4** | **247/330 (74.8%)** | **0.542** | **20/30** | **0/30** | **19/30** |
| Set A (30) | v2 | 248/330 (75.2%) | 0.675 | 24/30 | 1/30 | 8/30 |
| | v3 | 264/330 (80.0%) | 0.651 | 27/30 | 3/30 | 23/30 |
| | v4 | 258/330 (78.2%) | 0.663 | 22/30 | 1/30 | 22/30 |
| Seeds (5) | v2 | 50/55 | 0.800 | 4/5 | 2/5 | |
| | v3 | 52/55 | 0.684 | 5/5 | 0/5 | |
| | v4 | 50/55 | 0.769 | 4/5 | 1/5 | |
| Test (300, in distribution) | v2 | 3300/3300 | 1.000 | 300/300 | 300/300 | 300/300 |
| | v3 | 3300/3300 | 1.000 | 284/300 | 264/300 | 300/300 |
| | v4 | 3300/3300 | 1.000 | 300/300 | **300/300** | 300/300 |

"Document fields" are the 11 fields outside line items. Median CPU latency 26 ms (set B).

What it shows:

- The clause fixed the test set: v4 is back to 300/300, like v2.
- v4 keeps almost all of v3's payment-terms gain on set B (19/30 against v2's 7/30) and reads 11 more of set B's 330 document fields than v2. Line-item F1 and arithmetic on set B are the same as v2.
- v4 is below v3 on both hand-written sets (set B fields 247 against 261, whole documents 0 against 2), and below v2 on set A arithmetic (22/30 against 24/30) and set B whole documents (0/30 against 1/30). With 30 documents and one training seed per model, differences of a few documents are within run-to-run noise; this report does not separate them.

By the project's rule (better on the blind set, no large test loss), the v4 tagger qualifies to replace v2's. Switching the demo is d's decision.

## Decoder edge rules (2026-12-10)

Reading the v4 tagger's set B mistakes showed two that the decoder, not the model, can fix ([`student/decode.py`](../src/quote_distill/student/decode.py) `_edges`, mirrored in the demo's `decode.ts`):

- **Quote numbers cut short.** The tagger often stops a few characters inside the code ("Ref BWA-2212" read as "2212"; "KRE-P-2026-311" as "RE-P-2026-"). The stretch is now widened to the whole code: letters, digits and `/ _ -` on either side, a dot only inside it, trailing `- / _ .` dropped.
- **Separators on the supplier.** A dash carried over from the heading ("Boundary Line Fencing —") is dropped.

Neither rule changes a single gold span in the 300 test documents, the 11,993 + 999 v4 training and validation documents, or the 65 hand-written ones (a test checks the test set). The same model files were re-scored with the new decoder (`ood` runs 48522691105 for v4, 48522695096 for v2, 48522699864 for the published students, all with the test set):

| Set | Tagger | Quote number | Supplier | Document fields | Whole document |
|---|---|---|---|---|---|
| Set B | v2 | 15 → 27/30 | 25 → 25/30 | 236 → 248/330 | 1 → 1/30 |
| | v4 (demo) | 13 → 23/30 | 22 → 25/30 | 247 → 260/330 | 0 → 1/30 |
| Set A | v2 | 15 → 25/30 | 27 → 27/30 | 248 → 258/330 | 1 → 2/30 |
| | v4 (demo) | 17 → 27/30 | 26 → 27/30 | 258 → 269/330 | 1 → 1/30 |
| Test (300) | v2, v4 | unchanged | unchanged | 3300/3300 | 300/300 |

No prediction on the test set or the seeds changed for v2 or v4. The published (v1-data) tagger stays at 299/300 on the test set.

**Read with care.** These rules were found by reading set B's errors, so set B is no longer a blind check for them; the gain on set A (written earlier, also already read for the payment-terms fix) is the same size, which suggests the rules are not fitted to set B alone, but a fresh hand-written set would be the honest check. The Results table above keeps the decoder of the day it was scored; the README and [ood.md](ood.md) tables use the new one. With it, the v2 tagger matches or beats v4 on quote numbers, while v4 keeps its lead on payment terms (19/30 against 7/30 on set B) and overall document fields (260 against 248).

