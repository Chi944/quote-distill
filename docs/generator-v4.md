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

Not trained yet.
