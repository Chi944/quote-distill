# Generator v2: wider layouts and wording

The published students score 299/300 and 278/300 on the generator's own test set, and 0/30 on 30 quotations written by hand in new layouts ([ood.md](ood.md)). They learned the generator's five layouts and its fixed words, not quotations in general. Generator v2 is the attempt to fix that: the same schema and the same label rules, but more ways of printing a quotation.

**It worked when** every v2 document passes the label checks, the tagger's spans align on every one, v1 output stays byte-identical, no v2 training document shares a line with the hand-written set, and students retrained on v2 score better on the frozen 30 without losing much on the original test set. The first four are tested in CI (`tests/test_generator.py`). The last needs a retraining run and is reported below once it exists.

## What changed

`python -m quote_distill.generator.build --style v2` (or `generate(..., style="v2")`) samples from the v1 vocabulary plus [`generator/vocab_v2.py`](../src/quote_distill/generator/vocab_v2.py), and renders with ten layouts instead of five:

| Added | Examples |
|---|---|
| 5 layouts | `kv_table` (key: value header, shuffled and renamed columns), `delimited` (comma or tab rows pasted from a spreadsheet), `totals_first` (summary above an itemised breakdown), `numbered_lines` ("1) Desc - 4 ea @ $5.00 = $20.00"), `bare_columns` (aligned columns with no heading row) |
| Header words | Title as Quote, Price Quote, Estimate, Proposal, Offer or Pro Forma Quote; totals as Grand total, Total payable, Amount due, Nett total and others; also synonyms for Description, Subtotal, Discount, Quantity, Validity and Payment. About a third of documents keep each v1 word |
| Header shapes | Shuffled key: value fields (Ref, Doc no., Dated, Issue date, Bill to, Prepared for and others), title above or below the supplier |
| Vocabulary | 24 more supplier name words and 24 trades, 36 more items (printing, events, IT, catering, lab, roofing, solar, cleaning, furniture, packaging and others), 10 more lump sums, 12 more payment terms, 8 more customers |
| Values | All four of each locale's date formats (v1 uses three), 5 more quote number shapes, 6 more validity phrasings and 5 more "valid until" leads |

The schema, the units, the currencies and the arithmetic are unchanged, so labels mean exactly what they did. Style v1 draws the same random numbers in the same order as before, so the test set, the pilot and the published students' training data are untouched.

## Training data

`python -m quote_distill.student.data --generator v2 --out data/generated/student` builds 12,000 training and 1,000 validation documents (seeds 3 and 4; v1 used 1 and 2). Both pass every label check, every target round-trips exactly, and every document's spans align for the tagger (12,000/12,000 and 1,000/1,000). Text length is close to v1's: median 646 characters against 672.

On top of the test-set and pilot filters, any document that shares a line of 30 or more characters with a hand-written out-of-distribution document is dropped. None did: 0 of 13,000. The seeds aren't in that filter, because the v1 vocabulary was first drawn from them and an address line is shared by design.

**A limit to keep in mind.** The same author (Claude, in this project) wrote both the hand-written set and v2. v2 was written from general variation axes, not from those 30 documents, and no line is shared, but some words overlap: "Estimate", "Proposal" and "Grand total" are common words that appear in both. So a gain on the frozen 30 is partly a gain on wording we chose to add. A fair confirmation would be a second hand-written set, written after training by someone who hasn't seen v2.

## Retraining (free)

1. Open [`notebooks/train_tagger.ipynb`](../notebooks/train_tagger.ipynb) in Colab with a T4 GPU (or Kaggle, or your PC). `GENERATOR = "v2"` is already set. Run all: about 10 minutes.
2. Do the same with [`notebooks/train_generative.ipynb`](../notebooks/train_generative.ipynb). This one takes about an hour and a half. Keep the tab active so Colab doesn't disconnect.
3. In each notebook, either set `UPLOAD = True` in the last cell (with a Hugging Face write token saved as the Colab secret `HF_TOKEN`), or download the zip and the results file and attach them in the project thread. Uploads go to `v2/tagger/` and `v2/generative/`, beside the published models, so the demo is unchanged.
4. On GitHub, run the `ood` workflow with `folder = v2` and `test_set` ticked. It scores the new students on the frozen 30, the seeds and the 300-document test set, and pushes the predictions to a `results/ood-<run>` branch.

The demo moves to the v2 models only if they do better on the frozen 30 without a large loss on the test set. That's a separate change, decided with the numbers in hand.

## Results

### Tagger (retrained 2026-11-11)

Trained on the v2 data on an RTX 3050 (8 min 41 s). On the v2 validation set the fp32 ONNX file scores 998/1000 whole documents exact. It was then scored by the `ood` workflow (run 42958671532, `folder = v2`, `test_set` ticked) on a GitHub runner's CPU, the same way as the published tagger (run 42787629414). Predictions are in [`results/v2/`](../results/v2).

| Set | Measure | Published tagger (v1 data) | Retrained tagger (v2 data) |
|---|---|---|---|
| Hand-written, out-of-distribution (30) | Whole document exact | 0/30 (0.0%) | 1/30 (3.3%) |
| | Per-field exact | 565/888 (63.6%) | 619/876 (70.7%) |
| | Document fields exact | 240/330 (72.7%) | 248/330 (75.2%) |
| | Line-item F1 | 0.452 | 0.675 |
| | Arithmetic agrees with gold | 22/30 (73.3%) | 24/30 (80.0%) |
| Hand-written seeds (5) | Whole document exact | 1/5 (20.0%) | 2/5 (40.0%) |
| | Per-field exact | 108/193 (56.0%) | 127/193 (65.8%) |
| Frozen test set (300) | Whole document exact | 299/300 (99.7%) | 300/300 (100.0%) |

The retrained column includes the payment-terms decoder fix of 2026-12-07 (below); before it, the three changed cells were 615/876, 244/330 and 126/193. The published tagger's column is decoded without the fix.

Per-field exact counts line-item fields by position, so its denominator moves with the number of lines a model predicts (888 against 876).

**What it shows.** Nothing was lost on the generator's own test set, and line items on unseen layouts are found more often (precision 56/91, recall 56/75; F1 0.675 from 0.452). But the headline barely moved: 1 of 30 hand-written documents is fully right, and the document fields are almost unchanged (244/330 from 240/330). The weakest fields on the 30 are payment terms (4/30, unchanged), quote number (15/30, down from 22/30 with the published tagger) and currency (16/30, from 17/30); the gains are in supplier, totals and line items. Wider layouts and wording were not enough on their own; the tagger still misses phrasings and header shapes that neither generator style prints.

By the rule above this is better on the frozen 30 with no loss on the test set, so the v2 tagger qualifies to replace the published one. The gain is small; the demo was switched to it on 2026-11-15 together with the generative student.

The int8 file scored 68/1000 on the v2 validation set and was not uploaded, as with v1.

#### Payment terms: a decoder fix (2026-12-07)

Payment terms was the tagger's weakest field on the 30 (4/30). Reading its per-token tags showed why: it often finds the right words but other tags cut into the sentence, so one payment term comes out in pieces ("Cash or" | "cheque upon delivery", with a stray tag between), and the decoder kept only the first piece. The decoder now joins the pieces of a payment term that sit on one line, from the first piece's start to the last's end ([`student/decode.py`](../src/quote_distill/student/decode.py) and its TypeScript port, so the demo does the same). The model is unchanged: the predictions in `results/v2/` were re-decoded from the same `model.onnx` (sha256 `faadb4c4…`), and only the payment-terms field changed.

| Set | Payment terms exact, before | After | Whole document exact |
|---|---|---|---|
| Hand-written, out-of-distribution (30) | 4/30 | 8/30 | 1/30, unchanged |
| Hand-written seeds (5) | 3/5 | 4/5 | 2/5, unchanged |
| Frozen test set (300) | 300/300 | 300/300 | 300/300, unchanged |
| v2 validation set (1,000) | 1000/1000 | 1000/1000 | 998/1000, unchanged |

**Read the gain with care.** The fix was found by looking at the tagger's mistakes on the 30 hand-written documents, so that set is no longer a fully blind check for this change. The rule is general (it doesn't mention any wording), it leaves the in-distribution sets unchanged, and the 5 seeds, which weren't looked at, also gained one. The other payment-term errors need training data, not decoding: the tagger misses terms written as sentences beside the validity ("Valid 7 days. Payment 14 days.") and terms that start with the word Payment ("Payment in advance"). The generative student isn't affected; it writes its own JSON.

### Generative student (retrained 2026-11-13)

Trained on the v2 data on the same RTX 3050 8 GB (SmolLM2-360M-Instruct, 2 epochs, seed 0, max length 1536). To fit in 8 GB it used batch 2 with gradient accumulation 8 (the notebook uses 4 x 4, so the effective batch of 16 is the same) and saved a checkpoint every 50 steps so it could resume. On the v2 validation set the PyTorch model scores 995/1000 whole documents exact; the q4 ONNX file matches PyTorch on 90 of the first 100 and scores 90/100. Full training numbers are in `v2/generative-results.json` on Hugging Face.

It was then scored by the `ood` workflow (run 43562870507, `folder = v2`, `test_set` ticked) on a GitHub runner's CPU, the same way as the published generative student (run 42787629414). Predictions are in [`results/v2/`](../results/v2).

| Set | Measure | Published generative (v1 data) | Retrained generative (v2 data) |
|---|---|---|---|
| Hand-written, out-of-distribution (30) | Whole document exact | 0/30 (0.0%) | 1/30 (3.3%) |
| | Per-field exact | 450/780 (57.7%) | 570/780 (73.1%) |
| | Document fields exact | 173/330 (52.4%) | 231/330 (70.0%) |
| | Line-item F1 | 0.524 | 0.518 |
| | Arithmetic agrees with gold | 10/30 (33.3%) | 17/30 (56.7%) |
| | Output parsed as JSON | 21/30 (70.0%) | 26/30 (86.7%) |
| | CPU latency per document (median) | 10.7 s | 9.0 s |
| Hand-written seeds (5) | Whole document exact | 1/5 (20.0%) | 1/5 (20.0%) |
| | Per-field exact | 80/157 (51.0%) | 152/157 (96.8%) |
| | Document fields exact | 28/55 (50.9%) | 53/55 (96.4%) |
| Frozen test set (300) | Whole document exact | 278/300 (92.7%) | 275/300 (91.7%) |

**What it shows.** The generative student gained much more than the tagger from the wider generator. On the 30 hand-written documents every document field improved: quote number 19/30 (from 9/30), date 22/30 (from 12/30), supplier 23/30 (from 19/30), validity 24/30 (from 18/30). Fewer outputs are broken JSON (4 of 30 against 9 of 30). On the 5 seeds it now gets 53 of 55 document fields right, close to the teacher. Payment terms is still the weakest field (6/30, from 3/30), and line items did not improve (F1 0.518 against 0.524). Whole documents fully right are still rare: 1 of 30.

On the frozen test set it lost 3 documents (275/300 against 278/300). By the rule above (better on the frozen 30 without a large loss on the test set) it qualifies to replace the published generative student: it loses 1 point on the test set and gains 15 points of per-field accuracy on the hand-written set. The owner approved switching, and from 2026-11-15 the live demo loads both v2 students (`MODEL_SET: v2/` in [`pages.yml`](../.github/workflows/pages.yml)).
