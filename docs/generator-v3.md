# Generator v3: payment terms written many ways

Payment terms is the students' weakest field on hand-written quotations (the v2 tagger got 8/30 on the first set after the [decoder fix](generator-v2.md#payment-terms-a-decoder-fix-2026-12-07), and the v2 generative student 6/30). Generators v1 and v2 print payment terms one way: on a line of their own, as "Payment terms: <a term from a fixed list of 20>." Real quotations write them as sentences ("Payment is due 14 days after delivery"), under other labels ("Terms:", "Billing:"), and on the same line as the validity. Generator v3 is v2 with those added.

**It worked when** every v3 document passes the label checks and its spans align for the tagger, v1 and v2 output stay byte-identical, no v3 training document shares a line with either hand-written set, and students retrained on v3 do better on [set B](ood.md#set-b-written-2026-12-07), which was written and frozen before v3, without losing much on the test set. The first four are tested in CI (`tests/test_generator.py`); the last needs retraining and is reported below once it exists.

## What changed

`--style v3` (or `generate(..., style="v3")`, `student.data --generator v3`) draws every document exactly as v2 does, then replaces its validity and payment lines using [`generator/vocab_v3.py`](../src/quote_distill/generator/vocab_v3.py), with a random stream of its own:

| Axis | What v3 does |
|---|---|
| The term itself | Composed from parts instead of a list: a number of days counted from invoice, delivery, completion or statement; net N and end of month; a deposit and when the balance is due; a way to pay (with local ones, such as PayNow, DuitNow, BPAY, direct credit and ACH) and when; a day of the following month; and a few fixed phrases. About 9,500 distinct terms. |
| Label | 25% the v1 shape ("Payment terms: ..."), 35% another label ("Terms:", "Billing:", "Settlement:", "Terms of payment:" and others), 40% no label: a sentence that is itself the term ("Payment within 14 days of invoice", "Balance due on delivery", "A 30% deposit confirms the order, with the balance on completion"). When there is no label, the whole sentence is the gold value, as in the hand-written sets. |
| Placement | Validity and terms on one line in 60% of documents that print both (either order), sometimes after "Notes:" or "Remarks:". |

20% of documents print no payment terms, as in v1 and v2. The schema and the label rules are unchanged.

## Training data

`python -m quote_distill.student.data --generator v3 --out data/generated/student` builds 11,998 training and 999 validation documents (seeds 5 and 6). Every label passes the checks and every target round-trips. Three documents (2 training, 1 validation) were dropped for sharing a 30-character line with a hand-written document. 11,996 of the 11,998 training documents align for the tagger; the 2 that don't (a term that is printed twice) are left out of tagger training only. File hashes: train `1796fbcbeac0`, validation `f6f54710f16b` (checked by both notebooks).

## Read the results with care

v3 was written after reading the students' mistakes on the first hand-written set, so its composer can produce many of that set's payment terms word for word: 13 of the 30. That set can't judge v3 fairly any more. Set B was written before v3, and the composer produces 4 of its 29 stated payment terms word for word ("30 days end of month", "20th of the month following invoice", "net 20 days", "due upon receipt"; the first two were already in v1's list). Set B is the check that counts. The same author wrote set B and v3, so a set written by someone else would be a stronger test still.

## Retraining (free)

1. Merge this, then run [`notebooks/train_tagger.ipynb`](../notebooks/train_tagger.ipynb) (about 10 minutes on a T4 or the RTX 3050) and [`notebooks/train_generative.ipynb`](../notebooks/train_generative.ipynb) (about 1.5 hours on a Colab T4). Both already have `GENERATOR = "v3"`; with `UPLOAD = True` they upload to `v3/tagger/` and `v3/generative/` on Hugging Face, beside the demo's models.
2. Run the `ood` workflow with `folder = v3` and `test_set` ticked. It scores the new students on both hand-written sets, the seeds and the test set.
3. The demo moves to v3 only if it does better on set B without a large loss on the test set, and d agrees.

## Results

Not trained yet.
