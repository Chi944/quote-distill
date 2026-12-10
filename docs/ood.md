# Out-of-distribution check

The [frozen test set](test-set.md) comes from the same generator as the students' training data. It has its own random streams and shares no texts with training, but the templates, wording and kinds of goods are the same. That favours the students. This check scores them on quotations the generator didn't write.

## The step and how we know it worked

**Step.** Write 30 quotations by hand in layouts and wording the generator never produces, label them, have d hand-check them, freeze them, and score both students on them, with the 5 hand-written seeds alongside.

**It worked when** every label passes the deterministic checks (`python -m quote_distill.checks data/ood`, run in CI), the hand check is recorded below and the set is frozen (`python -m quote_distill.ood verify`, run in CI once frozen), and the tables below were written by `python -m quote_distill.ood report` from predictions made by the same ONNX files the demo loads.

## The documents

[`data/ood/`](../data/ood/) holds 30 quotations, 6 per locale, written in [`data/ood/author.py`](../data/ood/author.py). The script holds each document's text and its label as the printed raw strings; it derives each value by the [schema's rules](schema.md), and the checker confirms that every raw is in the text and every total adds up. What's new compared with the generator:

- **Layouts:** a chat message, emails with prices inside sentences, key: value blocks, semicolon-separated rows, a summary box printed above the items, a receipt, a boxed table with a SKU column, a cart, a contractor's bid, bilingual Malay and English headings, rows with no column headers, and columns in a new order.
- **Wording:** "Estimate", "Proposal", "Bid", "Price confirmation" and "Sebut harga" instead of "Quotation", and "Grand total", "Nett total", "To pay" and "Base bid" for the totals.
- **Goods and services:** AV rental, printing, catering, IT services, plants, lab equipment, marquee hire, solar, roofing, software seats and more, from suppliers outside the generator's name lists.

The schema and its rules are unchanged, so there are no new kinds of fields. Two known limits are left for later: Malaysia's SST and US sales tax aren't modelled (the schema's tax field is GST), so the Malaysian and US documents here either don't mention tax or say it isn't charged; and units outside the schema's vocabulary (such as "pax" or "unit") are avoided.

The 5 hand-written seeds in [`data/seeds/`](../data/seeds/) are scored too. They are the only other documents the generator didn't write, and the teacher's pilot already answered them, so they are the one place all three models can be compared off-distribution.

## Hand check

| Date | Documents checked | Problems found | Corrections |
|---|---|---|---|
| 2026-11-10 | 30/30 | 0/30 | None |

## Set B (written 2026-12-07)

The payment-terms decoder fix of 2026-12-07 was found by reading the tagger's mistakes on the 30 documents above, and the next step (wider payment-term wording in the generator, then retraining) is aimed at the same weakness. So the first 30 are no longer a blind check for that work. Set B is 30 more quotations, written by hand the same day, before any retraining, in [`data/ood-b/author.py`](../data/ood-b/author.py): 6 per locale, new suppliers, goods and layouts (a chat transcript, a cart, a bid form, pipe-separated rows, a bilingual Malay heading, prose emails and texts), and payment terms in the many shapes real quotations use, with and without a label. All 30 pass the checks (`python -m quote_distill.checks data/ood-b`, run in CI), and their lines are held out of the students' training data like the first set's (0 of the 13,000 v2 documents share one).

**It worked when** d has hand-checked all 30 and the result is recorded below, the set is frozen (`python -m quote_distill.ood freeze --set ood-b`, then verified in CI), and the current v2 students are scored on it before anything is retrained, as the baseline.

| Date | Documents checked | Problems found | Corrections |
|---|---|---|---|
| 2026-12-09 | 30/30 (d, on the check page; reported in the project thread as checked) | none reported | None |

**Baseline (2026-12-09).** The v2 students, which the live demo loads, were scored on set B before any retraining (`ood` workflow run 48305032811, the same model files as the set A rows). Tagger: 571/966 per-field (59.1%), whole document 1/30, payment terms 7/30. Generative: 485/774 per-field (62.7%), whole document 0/30, payment terms 5/30, 23/30 parsed. On set A the same models get payment terms 8/30 and 6/30, so set B is a little harder, not easier. The full tables are under Results below. Retrained students count as better only if they beat these numbers on set B.

The same author (Claude, in this project) wrote both sets and the generator, so set B is a fresh check for the models, not for the author's habits. A set written by someone else would be a stronger test still.

## Running it

The students run in GitHub Actions ([`.github/workflows/ood.yml`](../.github/workflows/ood.yml), started by hand): it downloads the published models from Hugging Face, runs [`student/evaluate.py`](../src/quote_distill/student/evaluate.py) on both sets on the runner's CPU, and pushes the predictions to a `results/ood-<run>` branch for a pull request. Then:

```bash
python -m quote_distill.ood report --results results/ood --retrained results/v2 --retrained results/v4
```

`--retrained` is optional and can be given more than once. Each folder's students get their own rows beside the published ones, named after the folder: v2 is both students retrained on generator v2 ([generator-v2.md](generator-v2.md)), v4 the tagger retrained on generator v4 ([generator-v4.md](generator-v4.md)). "live demo" marks the two models the published page loads. The v3 tagger, which the v4 one replaced, is compared in [generator-v3.md](generator-v3.md#results).

It refuses unless `data/ood` matches its frozen manifest. The teacher can't be re-run (the credits are gone), so its row covers the seeds only, from the pilot.

## Results

<!-- ood:start -->
Every rate is numerator/denominator; a missing or unparseable output counts as wrong in every field. Latency is onnxruntime on the scoring machine's CPU.

### Hand-written, out-of-distribution (30 documents)

| Model | Per-field exact match | Line-item F1 | Arithmetic agrees with gold | Whole document exact | Latency per doc (CPU) |
|---|---|---|---|---|---|
| Student: encoder tagger (v1 data) | 565/888 (63.6%) | 0.452 | 22/30 (73.3%) | 0/30 (0.0%) | 50 ms median |
| Student: generative (v1 data) | 450/780 (57.7%) | 0.524 | 10/30 (33.3%) | 0/30 (0.0%) | 10.7 s median |
| Student: encoder tagger (v2 data) | 619/876 (70.7%) | 0.675 | 24/30 (80.0%) | 1/30 (3.3%) | 32 ms median |
| Student: generative (v2 data, live demo) | 570/780 (73.1%) | 0.518 | 17/30 (56.7%) | 1/30 (3.3%) | 9.0 s median |
| Student: encoder tagger (v4 data, live demo) | 612/894 (68.5%) | 0.663 | 22/30 (73.3%) | 1/30 (3.3%) | 26 ms median |

Whole-document exact by locale:

| Locale | n | Student: encoder tagger (v1 data) | Student: generative (v1 data) | Student: encoder tagger (v2 data) | Student: generative (v2 data, live demo) | Student: encoder tagger (v4 data, live demo) |
|---|---|---|---|---|---|---|
| AU | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |
| MY | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 1/6 (16.7%) |
| NZ | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |
| SG | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 1/6 (16.7%) | 1/6 (16.7%) | 0/6 (0.0%) |
| US | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |

<details><summary>Student: encoder tagger (v1 data): 30 of 30 documents not exact</summary>

- **ood-01**: `supplier` gold ('Novatone AV Rentals Pte. Ltd.',) vs ('refresh',); `quote_number` gold ('NVT/AV/2611-07',) vs ('NV',); `total` gold ('1442.62',) vs not_stated; `payment_terms` gold ('50% deposit, balance on installation',) vs ('% deposit',); `line_items[0].description` gold ('65-inch interactive display',) vs ('-room AV',); `line_items[0].quantity` gold ('3',) vs not_stated; and 36 more
- **ood-02**: `subtotal` gold ('701.30',) vs not_stated; `total` gold ('741.48',) vs ('30.00',); `validity` gold ('2026-11-30',) vs not_stated; `payment_terms` gold ('cash or paynow on collection',) vs ('cash',); `discounts[0].amount` gold ('21.04',) vs ('4.00',)
- **ood-03**: `line_items[0].unit_price` gold ('18.90',) vs ('18.00',); `line_items[0].discount` gold not_stated vs ('amount', '90.00'); `line_items[1].description` gold ('Insulated food carrier 20L',) vs ('Insulated food carrier 20L;',); `line_items[1].discount` gold not_stated vs ('amount', '0.00'); `line_items[2].description` gold ('Chafing dish fuel, carton',) vs ('Chafing dish fuel, carton;',); `line_items[2].discount` gold not_stated vs ('amount', '0.00')
- **ood-04**: `subtotal` gold ('3260.00',) vs not_stated; `payment_terms` gold ('30 days from invoice',) vs ('from',); `gst.treatment` gold exclusive vs inclusive; `gst.amount` gold ('293.40',) vs not_stated; `line_items[0].line_total` gold ('2500.00',) vs not_stated
- **ood-05**: `supplier` gold ('Greenhook Garden Centre',) vs ('Green',); `payment_terms` gold ('cash on delivery',) vs ('on',); `line_items[0].description` gold ('terracotta pot 20cm',) vs ('x terracotta pot 20cm',); `line_items[1].description` gold ('seedling tray',) vs ('x',); `line_items[1].unit_price` gold ('1.15',) vs not_stated; `line_items[1].line_total` gold ('46.00',) vs not_stated; and 16 more
- **ood-06**: `payment_terms` gold ('100% within 30 days of installation',) vs ('-',); `gst.treatment` gold exclusive vs not_stated; `line_items[0].unit_price` gold ('2980.00',) vs not_stated; `line_items[0].line_total` gold ('2980.00',) vs not_stated
- **ood-07**: `quote_number` gold ('SEH-4471',) vs ('SE',); `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('1739.00',) vs not_stated; `total` gold ('1912.90',) vs ('1739.00',); `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('a 20% deposit confirms the booking; the balance is due 7 days before the event',) vs ('quote',); and 21 more
- **ood-08**: `currency` gold ('AUD',) vs not_stated
- **ood-09**: `validity` gold ('P45D',) vs not_stated; `payment_terms` gold ('payment 14 days',) vs not_stated; `line_items[0].description` gold ('Battery inverter 5 kW',) vs ('Battery inverter 5 kW*',); `line_items[0].quantity` gold ('3',) vs not_stated; `line_items[0].unit_price` gold ('219.00',) vs not_stated; `line_items[0].line_total` gold ('657.00',) vs not_stated; and 23 more
- **ood-10**: `currency` gold ('AUD',) vs not_stated; `line_items[0].quantity` gold ('40',) vs ('496',); `line_items[0].line_total` gold ('496.00',) vs not_stated; `line_items[1].quantity` gold ('40',) vs ('158',); `line_items[1].line_total` gold ('158.00',) vs not_stated; `line_items[2].quantity` gold ('2',) vs ('370',); and 5 more
- **ood-11**: `supplier` gold ('BLUEWREN MARINE ELECTRONICS PTY LTD',) vs ('BLUEWREN MARINE ELECTRONICS PTY LTD — EXPORT QUOTATION',); `quote_number` gold ('BME-EX-2026-019',) vs ('B',); `payment_terms` gold ('payment by telegraphic transfer before shipment',) vs ('payment',); `line_items[2].description` gold <missing> vs ('ic',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 3 more
- **ood-12**: `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('519.00',) vs not_stated; `total` gold ('570.90',) vs ('0.00',); `payment_terms` gold ('eft on order',) vs not_stated; `gst.treatment` gold exclusive vs not_stated; `gst.amount` gold ('51.90',) vs ('519.00',); and 8 more
- **ood-13**: `subtotal` gold ('2639.00',) vs not_stated; `payment_terms` gold ('invoices are payable on the 20th of the month following',) vs ('invoices',); `line_items[0].description` gold ('Stage 1 workshop facilitation',) vs ('Proposal and fee quote —',); `line_items[0].quantity` gold ('2',) vs not_stated; `line_items[0].unit` gold ('day',) vs not_stated; `line_items[0].unit_price` gold ('1125.00',) vs not_stated; and 16 more
- **ood-14**: `quote_number` gold ('KK-3020',) vs ('KK',); `currency` gold ('NZD',) vs not_stated; `payment_terms` gold ('payment on the 20th of the following month',) vs ('on',); `gst.treatment` gold inclusive vs not_charged; `line_items[0].quantity` gold ('30',) vs not_stated; `line_items[0].unit_price` gold ('22.50',) vs ('30.00',); and 3 more
- **ood-15**: `currency` gold ('NZD',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('booking confirmed on payment',) vs ('on payment;',); `line_items[1].description` gold ('Fire warden refresher',) vs ('site',); `line_items[1].quantity` gold ('8',) vs not_stated; `line_items[1].unit_price` gold ('36.00',) vs not_stated; and 8 more
- **ood-16**: `currency` gold ('NZD',) vs not_stated; `subtotal` gold ('528.00',) vs not_stated; `total` gold ('607.20',) vs ('528.00',); `payment_terms` gold ('payment 7 days',) vs ('tax',); `gst.treatment` gold exclusive vs not_stated
- **ood-17**: `supplier` gold ('Pohutukawa Signs Limited',) vs ('s',); `payment_terms` gold ('payment 50% upfront, 50% on install',) vs ('on install',); `gst.treatment` gold not_stated vs not_charged; `gst.rate` gold not_stated vs ('50',); `line_items[2].unit_price` gold ('64.50',) vs ('64.00',)
- **ood-18**: `quote_number` gold ('RVA-0087',) vs ('00',); `currency` gold ('NZD',) vs not_stated; `payment_terms` gold ('account customers 20th of month',) vs ('customers 20th of month',); `line_items[0].line_total` gold ('1860.00',) vs not_stated; `line_items[1].description` gold ('Labour',) vs ('our',)
- **ood-19**: `supplier` gold ('Cendana Lab Glassware Sdn. Bhd.',) vs ('SEBUT HARGA',); `validity` gold ('2026-12-05',) vs not_stated; `payment_terms` gold ('30 hari / 30 days',) vs ('30',)
- **ood-20**: `subtotal` gold ('4260.00',) vs not_stated; `total` gold ('4110.00',) vs ('4260.00',); `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('30% with po, 70% before delivery',) vs ('ivery',); `gst.rate` gold not_stated vs ('30',); `line_items[2].description` gold <missing> vs ('Del',); and 11 more
- **ood-21**: `currency` gold ('MYR',) vs not_stated; `payment_terms` gold ('cash or cheque upon delivery',) vs ('cash',); `line_items[0].unit_price` gold ('7.60',) vs not_stated; `line_items[1].unit_price` gold ('15.25',) vs ('25.00',)
- **ood-22**: `payment_terms` gold ('irrevocable l/c at sight',) vs ('irrevocable l/c at',)
- **ood-23**: `supplier` gold ('Seri Pandan Food Ingredients Sdn Bhd',) vs ('PRICE CONFIRMATION',); `payment_terms` gold ('payment 14 days from delivery',) vs ('payment',); `line_items[0].description` gold ('Coconut milk, UHT 1 litre carton',) vs ('Ing',); `line_items[0].quantity` gold ('24',) vs not_stated; `line_items[0].unit` gold ('l',) vs not_stated; `line_items[0].unit_price` gold ('11.75',) vs not_stated; and 12 more
- **ood-24**: `currency` gold ('MYR',) vs not_stated; `validity` gold ('P10D',) vs not_stated; `payment_terms` gold ('payment in advance',) vs not_stated; `line_items[0].discount` gold not_stated vs ('amount', '0.00')
- **ood-25**: `supplier` gold ('Bayou Bend Office Tech LLC',) vs ('Bayou Bend Office Tech LLC —',); `subtotal` gold ('1768.92',) vs not_stated; `validity` gold ('2026-12-04',) vs not_stated; `payment_terms` gold ('net 30 for approved accounts',) vs not_stated; `line_items[0].quantity` gold ('4',) vs not_stated; `line_items[0].discount` gold not_stated vs ('amount', '4.00'); and 8 more
- **ood-26**: `payment_terms` gold ('net 30',) vs not_stated; `line_items[0].quantity` gold ('200',) vs not_stated; `line_items[0].unit` gold ('each',) vs not_stated; `line_items[1].quantity` gold ('50',) vs not_stated; `line_items[1].unit` gold ('box',) vs not_stated; `line_items[2].quantity` gold ('1',) vs not_stated; and 1 more
- **ood-27**: `currency` gold ('USD',) vs not_stated; `subtotal` gold ('6420.00',) vs not_stated; `validity` gold ('P45D',) vs not_stated; `payment_terms` gold ('progress billing, net 15',) vs ('if not',); `line_items[0].description` gold ('Tear-off and re-roof, 30-yr shingle',) vs ('annex',); `line_items[0].quantity` gold ('2',) vs not_stated; and 26 more
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs ('CHM-Q-56',); `validity` gold ('2026-12-10',) vs not_stated
- **ood-29**: `quote_number` gold ('Q-2026-1187',) vs ('Q-2026-11',); `currency` gold ('USD',) vs not_stated; `payment_terms` gold ('monthly in advance, net 15',) vs ('illing',); `line_items[0].discount` gold not_stated vs ('amount', '0.00'); `line_items[1].discount` gold not_stated vs ('amount', '0.00'); `line_items[2].discount` gold not_stated vs ('amount', '0.00')
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs ('-',); `currency` gold ('USD',) vs not_stated; `payment_terms` gold ('wire transfer in advance',) vs ('charged on export',); `gst.treatment` gold not_charged vs not_stated; `discounts[0].description` gold <missing> vs ('tax',); `discounts[0].kind` gold <missing> vs amount; and 2 more

</details>

<details><summary>Student: generative (v1 data): 30 of 30 documents not exact</summary>

- **ood-01** (no output): `supplier` gold ('Novatone AV Rentals Pte. Ltd.',) vs <missing>; `quote_number` gold ('NVT/AV/2611-07',) vs <missing>; `date` gold ('2026-11-03',) vs <missing>; `currency` gold ('SGD',) vs <missing>; `subtotal` gold ('1323.50',) vs <missing>; `total` gold ('1442.62',) vs <missing>; and 17 more
- **ood-02**: `date` gold ('2026-11-09',) vs not_stated; `subtotal` gold ('701.30',) vs not_stated; `total` gold ('741.48',) vs ('701.30',); `discounts[0].description` gold ('Loyalty discount 3%',) vs ('Loyalty discount',); `discounts[0].kind` gold percent vs amount
- **ood-03**: `payment_terms` gold ('payment within 7 days of delivery',) vs not_stated; `line_items[1].description` gold ('Insulated food carrier 20L',) vs ('Insulated food carrier 20L;6 each',); `line_items[1].quantity` gold ('6',) vs ('1',); `line_items[1].unit` gold ('each',) vs ('box',)
- **ood-04**: `quote_number` gold ('CLD-2026-1144',) vs not_stated; `subtotal` gold ('3260.00',) vs not_stated; `gst.rate` gold ('9',) vs not_stated
- **ood-05** (no output): `supplier` gold ('Greenhook Garden Centre',) vs <missing>; `quote_number` gold not_stated vs <missing>; `date` gold not_stated vs <missing>; `currency` gold not_stated vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('271.00',) vs <missing>; and 23 more
- **ood-06**: `payment_terms` gold ('100% within 30 days of installation',) vs not_stated; `line_items[2].quantity` gold ('1',) vs not_stated; `line_items[2].unit_price` gold ('320.00',) vs not_stated; `discounts[0].description` gold ('Special discount',) vs ('Special discount -200.00',)
- **ood-07** (schema-invalid): `quote_number` gold ('SEH-4471',) vs not_stated; `subtotal` gold ('1739.00',) vs not_stated; `total` gold ('1912.90',) vs ('1739.00',); `payment_terms` gold ('a 20% deposit confirms the booking; the balance is due 7 days before the event',) vs not_stated; `line_items[0].description` gold ('Supply and erect 6x12 m marquee',) vs ('Marquee hire, Spring Fair',); `line_items[2].line_total` gold ('95.00',) vs ('95.00.00',)
- **ood-08**: `payment_terms` gold ('cod',) vs not_stated
- **ood-09**: `payment_terms` gold ('payment 14 days',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].unit` gold not_stated vs ('month',); `line_items[1].quantity` gold ('1',) vs not_stated; `line_items[1].unit` gold not_stated vs ('lot',); `line_items[1].unit_price` gold ('1480.00',) vs not_stated
- **ood-10** (no output): `supplier` gold ('Tea Tree Office Furniture Pty Ltd',) vs <missing>; `quote_number` gold ('TT-77310',) vs <missing>; `date` gold ('2026-11-03',) vs <missing>; `currency` gold ('AUD',) vs <missing>; `subtotal` gold ('1024.00',) vs <missing>; `total` gold ('1070.08',) vs <missing>; and 27 more
- **ood-11**: `supplier` gold ('BLUEWREN MARINE ELECTRONICS PTY LTD',) vs ('BLUEWREN MARINE ELECTRONICS PTY LTD — EXPORT QUOTATION',); `payment_terms` gold ('payment by telegraphic transfer before shipment',) vs not_stated; `gst.treatment` gold not_charged vs not_stated
- **ood-12** (schema-invalid): `quote_number` gold ('KCC-2210',) vs ('QUOTE KCC-2210',); `date` gold ('2026-11-01',) vs not_stated; `payment_terms` gold ('eft on order',) vs not_stated; `line_items[0].quantity` gold ('5',) vs ('74.90',); `line_items[0].unit_price` gold ('74.90',) vs ('374.50',); `line_items[0].line_total` gold ('374.50',) vs ('99.50',); and 5 more
- **ood-13** (schema-invalid): `quote_number` gold ('FGC-P-118',) vs not_stated; `date` gold ('2026-11-05',) vs not_stated; `subtotal` gold ('2639.00',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('invoices are payable on the 20th of the month following',) vs not_stated
- **ood-14**: `quote_number` gold ('KK-3020',) vs ('Quote KK-3020',); `payment_terms` gold ('payment on the 20th of the following month',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `line_items[2].unit` gold not_stated vs ('lot',)
- **ood-15** (schema-invalid): `quote_number` gold ('TTS-6602',) vs ('QUOTE TTS-6602',); `payment_terms` gold ('booking confirmed on payment',) vs not_stated; `line_items[0].unit` gold not_stated vs ('person',); `line_items[1].unit` gold not_stated vs ('person',); `discounts[0].description` gold ('10% group discount',) vs ('Less 10% group discount',)
- **ood-16**: `date` gold ('2026-11-12',) vs not_stated; `subtotal` gold ('528.00',) vs not_stated; `total` gold ('607.20',) vs ('528.00',); `payment_terms` gold ('payment 7 days',) vs not_stated
- **ood-17** (schema-invalid): `quote_number` gold ('PS-2026-552',) vs ('Quote 2026-552',); `date` gold ('2026-11-06',) vs not_stated; `payment_terms` gold ('payment 50% upfront, 50% on install',) vs not_stated; `line_items[0].unit` gold not_stated vs ('at',); `line_items[1].unit` gold not_stated vs ('each',); `line_items[2].unit` gold not_stated vs ('each',)
- **ood-18** (no output): `supplier` gold ('Rimu Valley Auto Electrical Ltd',) vs <missing>; `quote_number` gold ('RVA-0087',) vs <missing>; `date` gold ('2026-11-10',) vs <missing>; `currency` gold ('NZD',) vs <missing>; `subtotal` gold ('2310.00',) vs <missing>; `total` gold ('2656.50',) vs <missing>; and 23 more
- **ood-19** (no output): `supplier` gold ('Cendana Lab Glassware Sdn. Bhd.',) vs <missing>; `quote_number` gold ('CLG-SH-26-212',) vs <missing>; `date` gold ('2026-11-05',) vs <missing>; `currency` gold ('MYR',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('859.00',) vs <missing>; and 23 more
- **ood-20** (no output): `supplier` gold ('Kenanga Industrial Pumps Sdn Bhd',) vs <missing>; `quote_number` gold ('KIP/Q/2026/0778',) vs <missing>; `date` gold ('2026-11-09',) vs <missing>; `currency` gold ('MYR',) vs <missing>; `subtotal` gold ('4260.00',) vs <missing>; `total` gold ('4110.00',) vs <missing>; and 21 more
- **ood-21** (no output): `supplier` gold ('Teratai Stationery & Packaging Enterprise',) vs <missing>; `quote_number` gold ('TSP-1904',) vs <missing>; `date` gold ('2026-11-11',) vs <missing>; `currency` gold ('MYR',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('685.00',) vs <missing>; and 17 more
- **ood-22**: `quote_number` gold ('MSS-PQ-0093',) vs not_stated; `payment_terms` gold ('irrevocable l/c at sight',) vs not_stated
- **ood-23**: `supplier` gold ('Seri Pandan Food Ingredients Sdn Bhd',) vs ('PRICE CONFIRMATION',); `quote_number` gold ('SPF-PC-4410',) vs not_stated; `payment_terms` gold ('payment 14 days from delivery',) vs not_stated
- **ood-24** (schema-invalid): `quote_number` gold ('RSR/26/115',) vs ('SRR/26/115',); `date` gold ('2026-11-10',) vs not_stated; `currency` gold ('MYR',) vs not_stated; `validity` gold ('P10D',) vs ('P4W',); `payment_terms` gold ('payment in advance',) vs not_stated
- **ood-25** (no output): `supplier` gold ('Bayou Bend Office Tech LLC',) vs <missing>; `quote_number` gold ('BB-104417',) vs <missing>; `date` gold ('2026-11-04',) vs <missing>; `currency` gold ('USD',) vs <missing>; `subtotal` gold ('1768.92',) vs <missing>; `total` gold ('1768.92',) vs <missing>; and 23 more
- **ood-26** (no output): `supplier` gold ('Prairie Lark Fastener Supply Inc.',) vs <missing>; `quote_number` gold ('PLF-77-2091',) vs <missing>; `date` gold ('2026-11-09',) vs <missing>; `currency` gold ('USD',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('316.50',) vs <missing>; and 23 more
- **ood-27**: `subtotal` gold ('6420.00',) vs not_stated; `validity` gold ('P45D',) vs not_stated; `payment_terms` gold ('progress billing, net 15',) vs not_stated; `discounts[0].amount` gold ('481.50',) vs not_stated
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs ('Quotation CHM-Q-56012',); `date` gold ('2026-11-10',) vs not_stated
- **ood-29**: `date` gold ('2026-11-06',) vs not_stated; `payment_terms` gold ('monthly in advance, net 15',) vs not_stated; `line_items[0].quantity` gold ('1',) vs not_stated; `line_items[0].unit_price` gold ('1200.00',) vs not_stated
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs ('EXPORT QUOTE RSF-EXP-0442',); `date` gold ('2026-11-12',) vs not_stated; `payment_terms` gold ('wire transfer in advance',) vs not_stated

</details>

<details><summary>Student: encoder tagger (v2 data): 29 of 30 documents not exact</summary>

- **ood-01**: `quote_number` gold ('NVT/AV/2611-07',) vs ('NV',); `payment_terms` gold ('50% deposit, balance on installation',) vs ('balance on installation',); `gst.amount` gold ('119.12',) vs not_stated; `line_items[0].description` gold ('65-inch interactive display',) vs ('-',); `line_items[0].quantity` gold ('3',) vs not_stated; `line_items[0].unit` gold ('each',) vs not_stated; and 33 more
- **ood-03**: `quote_number` gold ('MCS-Q-0918',) vs ('-Q-0918',); `payment_terms` gold ('payment within 7 days of delivery',) vs ('payment within 7 days of',)
- **ood-04**: `subtotal` gold ('3260.00',) vs not_stated; `gst.amount` gold ('293.40',) vs ('293.00',); `line_items[0].line_total` gold ('2500.00',) vs ('40.00',)
- **ood-05**: `supplier` gold ('Greenhook Garden Centre',) vs ('can',); `payment_terms` gold ('cash on delivery',) vs not_stated; `line_items[0].description` gold ('terracotta pot 20cm',) vs ('x terracotta pot 20cm',); `line_items[1].description` gold ('seedling tray',) vs ('x seedling tray',); `line_items[2].description` gold ('potting mix 25L bag',) vs ('x potting mix 25L bag',); `line_items[3].description` gold <missing> vs ('deliver sat. payment cash on delivery',); and 5 more
- **ood-06**: `currency` gold ('SGD',) vs not_stated; `payment_terms` gold ('100% within 30 days of installation',) vs ('within 30 days of',); `line_items[0].line_total` gold ('2980.00',) vs not_stated; `discounts[0].amount` gold ('200.00',) vs ('-200.00',)
- **ood-07**: `quote_number` gold ('SEH-4471',) vs not_stated; `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('1739.00',) vs not_stated; `total` gold ('1912.90',) vs ('1739.00',); `payment_terms` gold ('a 20% deposit confirms the booking; the balance is due 7 days before the event',) vs not_stated; `gst.rate` gold not_stated vs ('20',); and 35 more
- **ood-08**: `currency` gold ('AUD',) vs not_stated
- **ood-09**: `quote_number` gold ('WRS-0451',) vs ('RS',); `validity` gold ('P45D',) vs ('P14D',); `payment_terms` gold ('payment 14 days',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('Battery inverter 5 kW',) vs ('Battery inverter 5 kW*',)
- **ood-10**: `quote_number` gold ('TT-77310',) vs ('77',); `currency` gold ('AUD',) vs not_stated; `line_items[0].quantity` gold ('40',) vs ('0',); `line_items[0].line_total` gold ('496.00',) vs not_stated; `line_items[1].quantity` gold ('40',) vs ('0',); `line_items[1].line_total` gold ('158.00',) vs not_stated; and 3 more
- **ood-11**: `payment_terms` gold ('payment by telegraphic transfer before shipment',) vs ('by telegraphic transfer before shipment',); `gst.treatment` gold not_charged vs not_stated; `line_items[0].unit_price` gold ('3600.00',) vs ('3.00',); `line_items[2].description` gold <missing> vs ('telegraphic',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 3 more
- **ood-12**: `quote_number` gold ('KCC-2210',) vs ('22',); `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('519.00',) vs not_stated; `total` gold ('570.90',) vs ('519.00',); `payment_terms` gold ('eft on order',) vs ('eft',); `line_items[2].quantity` gold ('1',) vs ('45',); and 1 more
- **ood-13**: `subtotal` gold ('2639.00',) vs not_stated; `total` gold ('3034.85',) vs ('2639.00',); `payment_terms` gold ('invoices are payable on the 20th of the month following',) vs not_stated; `line_items[0].description` gold ('Stage 1 workshop facilitation',) vs ('Proposal and fee quote',); `line_items[0].quantity` gold ('2',) vs not_stated; `line_items[0].unit` gold ('day',) vs not_stated; and 17 more
- **ood-14**: `quote_number` gold ('KK-3020',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `payment_terms` gold ('payment on the 20th of the following month',) vs not_stated; `gst.treatment` gold inclusive vs exclusive
- **ood-15**: `quote_number` gold ('TTS-6602',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('booking confirmed on payment',) vs ('on payment',); `line_items[1].description` gold ('Fire warden refresher',) vs ('site',); `line_items[1].quantity` gold ('8',) vs not_stated; and 15 more
- **ood-16**: `currency` gold ('NZD',) vs not_stated; `subtotal` gold ('528.00',) vs not_stated; `total` gold ('607.20',) vs ('528.00',); `payment_terms` gold ('payment 7 days',) vs not_stated; `line_items[0].description` gold ('Seedlings, flax (Phormium), 1 L pots',) vs ('Seedlings, flax',); `line_items[0].quantity` gold ('120',) vs not_stated; and 20 more
- **ood-17**: `payment_terms` gold ('payment 50% upfront, 50% on install',) vs not_stated; `gst.rate` gold not_stated vs ('50',); `line_items[3].description` gold <missing> vs ('front',); `line_items[3].quantity` gold <missing> vs not_stated; `line_items[3].unit` gold <missing> vs not_stated; `line_items[3].unit_price` gold <missing> vs not_stated; and 6 more
- **ood-18**: `quote_number` gold ('RVA-0087',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `payment_terms` gold ('account customers 20th of month',) vs not_stated; `line_items[0].line_total` gold ('1860.00',) vs not_stated
- **ood-19**: `supplier` gold ('Cendana Lab Glassware Sdn. Bhd.',) vs ('SEBUT HARGA',); `validity` gold ('2026-12-05',) vs not_stated; `payment_terms` gold ('30 hari / 30 days',) vs ('30 h',)
- **ood-20**: `quote_number` gold ('KIP/Q/2026/0778',) vs ('Q/2026/0778',); `subtotal` gold ('4260.00',) vs not_stated; `total` gold ('4110.00',) vs ('4260.00',); `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('30% with po, 70% before delivery',) vs (', 70% before delivery',); `gst.rate` gold not_stated vs ('30',); and 5 more
- **ood-21**: `currency` gold ('MYR',) vs not_stated
- **ood-22**: `quote_number` gold ('MSS-PQ-0093',) vs ('MSS-',); `payment_terms` gold ('irrevocable l/c at sight',) vs ('irrevocable l/',)
- **ood-23**: `supplier` gold ('Seri Pandan Food Ingredients Sdn Bhd',) vs ('PRICE CONFIRMATION',); `payment_terms` gold ('payment 14 days from delivery',) vs not_stated
- **ood-24**: `quote_number` gold ('RSR/26/115',) vs ('SR/26/115',); `currency` gold ('MYR',) vs not_stated; `payment_terms` gold ('payment in advance',) vs ('in',)
- **ood-25**: `total` gold ('1768.92',) vs not_stated; `payment_terms` gold ('net 30 for approved accounts',) vs not_stated
- **ood-26**: `payment_terms` gold ('net 30',) vs not_stated; `line_items[0].quantity` gold ('200',) vs not_stated; `line_items[1].quantity` gold ('50',) vs not_stated; `line_items[2].quantity` gold ('1',) vs not_stated
- **ood-27**: `currency` gold ('USD',) vs not_stated; `subtotal` gold ('6420.00',) vs ('420.00',); `validity` gold ('P45D',) vs not_stated; `line_items[0].description` gold ('Tear-off and re-roof, 30-yr shingle',) vs ('Library annex re-roof',); `line_items[0].quantity` gold ('2',) vs not_stated; `line_items[0].unit` gold ('lot',) vs not_stated; and 27 more
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs ('56',); `currency` gold ('USD',) vs not_stated
- **ood-29**: `quote_number` gold ('Q-2026-1187',) vs ('Q-2026-11',)
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs not_stated; `currency` gold ('USD',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('wire transfer in advance',) vs ('on',); `gst.treatment` gold not_charged vs not_stated; `line_items[2].description` gold <missing> vs ('Sales',); and 17 more

</details>

<details><summary>Student: generative (v2 data, live demo): 29 of 30 documents not exact</summary>

- **ood-01** (no output): `supplier` gold ('Novatone AV Rentals Pte. Ltd.',) vs <missing>; `quote_number` gold ('NVT/AV/2611-07',) vs <missing>; `date` gold ('2026-11-03',) vs <missing>; `currency` gold ('SGD',) vs <missing>; `subtotal` gold ('1323.50',) vs <missing>; `total` gold ('1442.62',) vs <missing>; and 17 more
- **ood-03**: `payment_terms` gold ('payment within 7 days of delivery',) vs not_stated
- **ood-04**: `subtotal` gold ('3260.00',) vs not_stated
- **ood-05** (no output): `supplier` gold ('Greenhook Garden Centre',) vs <missing>; `quote_number` gold not_stated vs <missing>; `date` gold not_stated vs <missing>; `currency` gold not_stated vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('271.00',) vs <missing>; and 23 more
- **ood-06**: `payment_terms` gold ('100% within 30 days of installation',) vs not_stated; `line_items[2].quantity` gold ('1',) vs not_stated; `line_items[2].unit_price` gold ('320.00',) vs not_stated
- **ood-07**: `subtotal` gold ('1739.00',) vs not_stated; `total` gold ('1912.90',) vs ('1739.00',); `payment_terms` gold ('a 20% deposit confirms the booking; the balance is due 7 days before the event',) vs not_stated
- **ood-08**: `currency` gold ('AUD',) vs not_stated; `payment_terms` gold ('cod',) vs not_stated
- **ood-09**: `payment_terms` gold ('payment 14 days',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `gst.amount` gold ('194.27',) vs not_stated; `line_items[0].unit` gold not_stated vs ('month',); `line_items[1].quantity` gold ('1',) vs not_stated; `line_items[1].unit` gold not_stated vs ('lot',); and 1 more
- **ood-10**: `quote_number` gold ('TT-77310',) vs ('Quotation TT-77310',); `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('1024.00',) vs not_stated; `line_items[0].description` gold ('Desk cable tray',) vs ('12.40 Desk cable tray',); `line_items[0].line_total` gold ('496.00',) vs ('12.40',); `line_items[1].description` gold ('Cable tie mount',) vs ('3.95 Cable tie mount',); and 6 more
- **ood-11**: `payment_terms` gold ('payment by telegraphic transfer before shipment',) vs not_stated; `gst.treatment` gold not_charged vs not_stated; `line_items[0].quantity` gold ('1',) vs ('3600',)
- **ood-12** (schema-invalid): `payment_terms` gold ('eft on order',) vs not_stated; `line_items[0].quantity` gold ('5',) vs ('374.50',); `line_items[1].quantity` gold ('5',) vs ('99.50',); `line_items[2].quantity` gold ('1',) vs ('45',); `line_items[2].unit` gold not_stated vs ('each',); `line_items[2].line_total` gold ('45.00',) vs ('145.00',)
- **ood-13**: `subtotal` gold ('2639.00',) vs not_stated; `payment_terms` gold ('invoices are payable on the 20th of the month following',) vs not_stated; `line_items[1].description` gold ('Travel and materials',) vs ('Travel and materials 1 lot',)
- **ood-14**: `quote_number` gold ('KK-3020',) vs ('Quote KK-3020',); `payment_terms` gold ('payment on the 20th of the following month',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `gst.amount` gold ('122.87',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); and 1 more
- **ood-15**: `quote_number` gold ('TTS-6602',) vs ('QUOTE TTS-6602',); `payment_terms` gold ('booking confirmed on payment',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `discounts[0].description` gold ('10% group discount',) vs ('Less 10% group discount',)
- **ood-16** (schema-invalid): `subtotal` gold ('528.00',) vs not_stated; `total` gold ('607.20',) vs ('528.00',); `payment_terms` gold ('payment 7 days',) vs not_stated; `line_items[0].description` gold ('Seedlings, flax (Phormium), 1 L pots',) vs ('Seedlings, flax (Phormium)',); `line_items[0].quantity` gold ('120',) vs <missing>
- **ood-17**: `date` gold ('2026-11-06',) vs not_stated; `payment_terms` gold ('payment 50% upfront, 50% on install',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `line_items[2].unit` gold not_stated vs ('each',)
- **ood-18** (no output): `supplier` gold ('Rimu Valley Auto Electrical Ltd',) vs <missing>; `quote_number` gold ('RVA-0087',) vs <missing>; `date` gold ('2026-11-10',) vs <missing>; `currency` gold ('NZD',) vs <missing>; `subtotal` gold ('2310.00',) vs <missing>; `total` gold ('2656.50',) vs <missing>; and 23 more
- **ood-19**: `supplier` gold ('Cendana Lab Glassware Sdn. Bhd.',) vs ('SEBUT HARGA / QUOTATION',); `payment_terms` gold ('30 hari / 30 days',) vs ('30 day',)
- **ood-20**: `subtotal` gold ('4260.00',) vs not_stated; `total` gold ('4110.00',) vs ('4260.00',); `payment_terms` gold ('30% with po, 70% before delivery',) vs not_stated
- **ood-21**: `payment_terms` gold ('cash or cheque upon delivery',) vs not_stated
- **ood-22**: `quote_number` gold ('MSS-PQ-0093',) vs not_stated; `payment_terms` gold ('irrevocable l/c at sight',) vs not_stated; `line_items[0].quantity` gold ('1',) vs ('4200',); `line_items[1].quantity` gold ('1',) vs ('650',)
- **ood-23**: `supplier` gold ('Seri Pandan Food Ingredients Sdn Bhd',) vs ('Pandan Food Ingredients Sdn Bhd',); `payment_terms` gold ('payment 14 days from delivery',) vs not_stated
- **ood-24** (schema-invalid): `quote_number` gold ('RSR/26/115',) vs ('SRR/26/115',); `currency` gold ('MYR',) vs not_stated; `validity` gold ('P10D',) vs ('P4W',); `payment_terms` gold ('payment in advance',) vs ('none',); `line_items[0].quantity` gold ('3',) vs not_stated; `line_items[0].unit` gold ('set',) vs ('lot',); and 3 more
- **ood-25** (no output): `supplier` gold ('Bayou Bend Office Tech LLC',) vs <missing>; `quote_number` gold ('BB-104417',) vs <missing>; `date` gold ('2026-11-04',) vs <missing>; `currency` gold ('USD',) vs <missing>; `subtotal` gold ('1768.92',) vs <missing>; `total` gold ('1768.92',) vs <missing>; and 23 more
- **ood-26** (schema-invalid): `supplier` gold ('Prairie Lark Fastener Supply Inc.',) vs ('Prairie Lark Lark Fastener Supply Inc.',); `quote_number` gold ('PLF-77-2091',) vs ('Quote PLF-77-2091',); `currency` gold ('USD',) vs not_stated; `line_items[0].description` gold ('Hex bolt 3/8-16 x 1-1/2, zinc',) vs ('Hex bolt 3/8-16 x 1-1/2',); `line_items[0].quantity` gold ('200',) vs ('84',); `line_items[1].description` gold ('Wood screw #8 x 1-1/4, box of 100',) vs ('Wood screw #8 x 1-1/4',); and 3 more
- **ood-27**: `subtotal` gold ('6420.00',) vs not_stated; `validity` gold ('P45D',) vs not_stated; `payment_terms` gold ('progress billing, net 15',) vs not_stated; `discounts[0].amount` gold ('481.50',) vs not_stated
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs ('Quote CHM-Q-56012',); `date` gold ('2026-11-10',) vs not_stated
- **ood-29**: `date` gold ('2026-11-06',) vs not_stated; `line_items[0].quantity` gold ('1',) vs not_stated; `line_items[0].unit_price` gold ('1200.00',) vs not_stated
- **ood-30**: `date` gold ('2026-11-12',) vs not_stated; `payment_terms` gold ('wire transfer in advance',) vs not_stated

</details>

<details><summary>Student: encoder tagger (v4 data, live demo): 29 of 30 documents not exact</summary>

- **ood-01**: `quote_number` gold ('NVT/AV/2611-07',) vs ('/2611-07',); `line_items[0].description` gold ('65-inch interactive display',) vs ('of the 65-inch interactive display',); `line_items[1].quantity` gold ('1',) vs not_stated; `line_items[1].unit` gold ('lot',) vs not_stated; `line_items[1].unit_price` gold ('86.00',) vs not_stated; `line_items[2].description` gold <missing> vs ('1',); and 9 more
- **ood-02**: `gst.treatment` gold exclusive vs not_stated
- **ood-03**: `quote_number` gold ('MCS-Q-0918',) vs ('-Q-0918',); `validity` gold ('P14D',) vs not_stated; `payment_terms` gold ('payment within 7 days of delivery',) vs ('14 days. payment within 7 days of delivery',)
- **ood-04**: `subtotal` gold ('3260.00',) vs not_stated; `line_items[0].line_total` gold ('2500.00',) vs not_stated
- **ood-05**: `supplier` gold ('Greenhook Garden Centre',) vs ('Garden Centre',); `payment_terms` gold ('cash on delivery',) vs ('. payment cash on delivery',); `line_items[1].description` gold ('seedling tray',) vs ('x seedling tray',)
- **ood-06**: `supplier` gold ('Quartzline Scientific Pte Ltd',) vs ('zline Scientific Pte Ltd',); `line_items[0].line_total` gold ('2980.00',) vs not_stated; `discounts[0].amount` gold ('200.00',) vs ('-200.00',)
- **ood-07**: `quote_number` gold ('SEH-4471',) vs ('SE',); `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('1739.00',) vs not_stated; `total` gold ('1912.90',) vs ('1739.00',); `line_items[0].description` gold ('Supply and erect 6x12 m marquee',) vs ('Mar',); `line_items[0].quantity` gold ('2',) vs not_stated; and 25 more
- **ood-08**: `quote_number` gold ('Q-26-889',) vs ('-',); `currency` gold ('AUD',) vs not_stated
- **ood-09**: `supplier` gold ('Wombat Ridge Solar Pty Ltd',) vs ('W',); `validity` gold ('P45D',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `gst.rate` gold ('10',) vs not_stated
- **ood-10**: `date` gold ('2026-11-03',) vs not_stated; `currency` gold ('AUD',) vs not_stated; `total` gold ('1070.08',) vs not_stated; `validity` gold ('P60D',) vs not_stated; `gst.rate` gold ('10',) vs ('5',); `line_items[0].quantity` gold ('40',) vs ('0',); and 13 more
- **ood-11**: `supplier` gold ('BLUEWREN MARINE ELECTRONICS PTY LTD',) vs ('BLUEWREN MARINE ELECTRONICS PTY LTD —',); `gst.treatment` gold not_charged vs exclusive
- **ood-12**: `currency` gold ('AUD',) vs not_stated; `subtotal` gold ('519.00',) vs not_stated; `total` gold ('570.90',) vs ('519.00',); `line_items[0].quantity` gold ('5',) vs not_stated; `line_items[0].unit` gold ('box',) vs not_stated; `line_items[0].unit_price` gold ('74.90',) vs not_stated; and 28 more
- **ood-13**: `subtotal` gold ('2639.00',) vs not_stated; `gst.amount` gold ('395.85',) vs ('2639.00',)
- **ood-14**: `quote_number` gold ('KK-3020',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `gst.treatment` gold inclusive vs exclusive
- **ood-15** (schema-invalid): `quote_number` gold ('TTS-6602',) vs ('-6602',); `currency` gold ('NZD',) vs not_stated; `total` gold ('1473.84',) vs not_stated; `payment_terms` gold ('booking confirmed on payment',) vs ('booking confirmed on payment;',); `gst.rate` gold ('15',) vs not_stated; `line_items[1].description` gold ('Fire warden refresher',) vs ('site',); and 16 more
- **ood-16**: `currency` gold ('NZD',) vs not_stated; `subtotal` gold ('528.00',) vs not_stated; `total` gold ('607.20',) vs ('528.00',); `line_items[0].description` gold ('Seedlings, flax (Phormium), 1 L pots',) vs ('Seedlings, flax',); `line_items[0].quantity` gold ('120',) vs not_stated; `line_items[0].unit` gold ('each',) vs not_stated; and 19 more
- **ood-17**: `date` gold ('2026-11-06',) vs not_stated; `line_items[0].description` gold ('Shopfront lightbox 2400 x 600',) vs ('Sign',); `line_items[0].quantity` gold ('1',) vs not_stated; `line_items[0].unit_price` gold ('860.00',) vs not_stated; `line_items[0].line_total` gold ('860.00',) vs not_stated; `line_items[1].description` gold ('Vinyl window graphics',) vs ('Shopfront lightbox 2400 x 600',); and 13 more
- **ood-18**: `quote_number` gold ('RVA-0087',) vs not_stated; `currency` gold ('NZD',) vs not_stated
- **ood-19**: `validity` gold ('2026-12-05',) vs not_stated; `line_items[3].description` gold <missing> vs ('hing',); `line_items[3].quantity` gold <missing> vs not_stated; `line_items[3].unit` gold <missing> vs not_stated; `line_items[3].unit_price` gold <missing> vs not_stated; `line_items[3].discount` gold <missing> vs not_stated; and 1 more
- **ood-20**: `quote_number` gold ('KIP/Q/2026/0778',) vs ('Q/2026/0778',); `subtotal` gold ('4260.00',) vs ('0.00',); `total` gold ('4110.00',) vs ('4260.00',); `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('30% with po, 70% before delivery',) vs ('4-6 weeks. validity 30 days. payment: 30% with po, 70% before delivery',); `line_items[2].description` gold <missing> vs ('Del',); and 11 more
- **ood-21**: `currency` gold ('MYR',) vs not_stated
- **ood-22**: `date` gold ('2026-11-02',) vs ('2026-02-11',)
- **ood-24**: `quote_number` gold ('RSR/26/115',) vs ('26/',); `date` gold ('2026-11-10',) vs not_stated; `currency` gold ('MYR',) vs not_stated; `validity` gold ('P10D',) vs not_stated; `payment_terms` gold ('payment in advance',) vs ('ental period 4 weeks; quote valid 10 days. payment in advance',); `line_items[0].description` gold ('Frame scaffold set (rental)',) vs ('Frame scaffold set',); and 20 more
- **ood-25**: `line_items[0].description` gold ('27" monitor, USB-C',) vs ('27',); `line_items[0].quantity` gold ('4',) vs not_stated; `line_items[0].unit_price` gold ('349.99',) vs not_stated; `line_items[0].line_total` gold ('1399.96',) vs not_stated; `line_items[1].description` gold ('Monitor arm, single',) vs ('monitor, USB-C',); `line_items[1].unit_price` gold ('79.99',) vs ('349.99',); and 15 more
- **ood-26**: `quote_number` gold ('PLF-77-2091',) vs ('F-77-2091',); `payment_terms` gold ('net 30',) vs ('30',); `line_items[0].quantity` gold ('200',) vs not_stated; `line_items[1].description` gold ('Wood screw #8 x 1-1/4, box of 100',) vs ('Wood screw #',); `line_items[1].quantity` gold ('50',) vs ('8',); `line_items[1].unit_price` gold ('3.15',) vs not_stated; and 12 more
- **ood-27**: `currency` gold ('USD',) vs not_stated; `subtotal` gold ('6420.00',) vs ('420.00',); `validity` gold ('P45D',) vs not_stated; `payment_terms` gold ('progress billing, net 15',) vs ('bid may be withdrawn if not accepted within 45 days. payment: progress billing, net 15',); `line_items[2].description` gold <missing> vs ('Base',); `line_items[2].quantity` gold <missing> vs not_stated; and 12 more
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs ('M-Q-56012',); `date` gold ('2026-11-10',) vs not_stated
- **ood-29**: `quote_number` gold ('Q-2026-1187',) vs ('26-1187',); `date` gold ('2026-11-06',) vs not_stated; `currency` gold ('USD',) vs not_stated
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs not_stated; `payment_terms` gold ('wire transfer in advance',) vs ('tax not charged on export',); `gst.treatment` gold not_charged vs not_stated; `discounts[0].description` gold <missing> vs ('Sales',); `discounts[0].kind` gold <missing> vs amount; `discounts[0].rate` gold <missing> vs not_stated; and 1 more

</details>

### Hand-written set B, written before retraining for payment terms (30 documents)

| Model | Per-field exact match | Line-item F1 | Arithmetic agrees with gold | Whole document exact | Latency per doc (CPU) |
|---|---|---|---|---|---|
| Student: encoder tagger (v2 data) | 571/966 (59.1%) | 0.542 | 20/30 (66.7%) | 1/30 (3.3%) | 31 ms median |
| Student: generative (v2 data, live demo) | 485/774 (62.7%) | 0.338 | 9/30 (30.0%) | 0/30 (0.0%) | 7.3 s median |
| Student: encoder tagger (v4 data, live demo) | 555/900 (61.7%) | 0.542 | 20/30 (66.7%) | 0/30 (0.0%) | 26 ms median |

Whole-document exact by locale:

| Locale | n | Student: encoder tagger (v2 data) | Student: generative (v2 data, live demo) | Student: encoder tagger (v4 data, live demo) |
|---|---|---|---|---|
| AU | 6 | 1/6 (16.7%) | 0/6 (0.0%) | 0/6 (0.0%) |
| MY | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |
| NZ | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |
| SG | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |
| US | 6 | 0/6 (0.0%) | 0/6 (0.0%) | 0/6 (0.0%) |

<details><summary>Student: encoder tagger (v2 data): 29 of 30 documents not exact</summary>

- **oodb-01**: `supplier` gold ('Brightwave Aircon Services',) vs ('Services',); `quote_number` gold ('BWA-2212',) vs ('WA',); `date` gold ('2026-12-02',) vs not_stated; `subtotal` gold ('2875.00',) vs not_stated; `total` gold ('3133.75',) vs not_stated; `validity` gold ('P14D',) vs not_stated; and 28 more
- **oodb-02**: `date` gold ('2026-12-01',) vs ('2026-12-19',); `validity` gold not_stated vs ('P7D',); `payment_terms` gold ('30% deposit to confirm, remainder on the event day',) vs ('deposit to confirm, remainder on the event day',); `gst.rate` gold ('9',) vs ('5',); `line_items[0].description` gold ('Buffet set B (min. 40 pax)',) vs ('Buffet set B (min. 40',); `line_items[0].quantity` gold ('40',) vs not_stated; and 26 more
- **oodb-03**: `currency` gold ('SGD',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('payment within 30 days of invoice date',) vs ('days of invoice date',); `line_items[2].description` gold <missing> vs ('onsite configuration',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 3 more
- **oodb-04**: `quote_number` gold ('HRI/2026/118',) vs ('/2026/118',); `payment_terms` gold ('progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[2].description` gold <missing> vs ('Progress payments',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 25 more
- **oodb-05**: `currency` gold ('SGD',) vs not_stated; `total` gold ('626.75',) vs not_stated; `line_items[0].quantity` gold ('150',) vs not_stated; `line_items[0].unit` gold ('box',) vs not_stated; `line_items[0].unit_price` gold ('2.35',) vs not_stated; `line_items[0].line_total` gold ('352.50',) vs not_stated; and 20 more
- **oodb-06**: `quote_number` gold ('SPE-H-7731',) vs ('SPE-H-77',); `payment_terms` gold ('full payment 3 days before the event',) vs not_stated; `discounts[0].amount` gold ('120.00',) vs ('-120.00',)
- **oodb-08**: `supplier` gold ('Southern Cross Office Supply',) vs ('Cross Office',); `quote_number` gold ('QTE-889021',) vs ('TE-889021',); `subtotal` gold not_stated vs ('8028.00',); `total` gold ('8028.00',) vs not_stated; `payment_terms` gold ('pay by credit card or paypal at checkout',) vs ('pay by',); `gst.treatment` gold inclusive vs exclusive; and 6 more
- **oodb-09**: `supplier` gold ('Gumleaf Arborists Pty Ltd',) vs ('um',); `subtotal` gold ('3030.00',) vs not_stated; `total` gold ('3333.00',) vs not_stated; `validity` gold ('P60D',) vs not_stated; `payment_terms` gold ('invoice is payable 7 days from the job date',) vs not_stated; `gst.amount` gold ('303.00',) vs ('3030.00',); and 22 more
- **oodb-10**: `quote_number` gold ('TQ-55219',) vs ('Q',); `subtotal` gold ('1771.00',) vs not_stated; `total` gold ('1889.66',) vs ('1771.00',); `validity` gold ('P14D',) vs not_stated; `payment_terms` gold ('30 days end of month',) vs ('30 days end of month. prices firm for 14 days',); `discounts[0].amount` gold ('53.13',) vs ('-53.13',)
- **oodb-11**: `quote_number` gold ('KRE-P-2026-311',) vs ('-2026',); `gst.rate` gold not_stated vs ('2',)
- **oodb-12**: `total` gold ('6424.00',) vs not_stated; `payment_terms` gold ('a $500 deposit secures your install date, with the balance due on commissioning',) vs ('state battery',); `gst.treatment` gold exclusive vs not_charged; `gst.amount` gold ('584.00',) vs not_stated; `line_items[0].description` gold ('10kWh home battery modules',) vs ('Battery upgrade quote',); `line_items[0].quantity` gold ('2',) vs not_stated; and 31 more
- **oodb-13**: `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('payment on completion of the job',) vs ('on',)
- **oodb-14**: `quote_number` gold ('HC-2311',) vs ('23',); `subtotal` gold not_stated vs ('6780.00',); `total` gold ('6780.00',) vs not_stated; `payment_terms` gold ('half up front, half on fitting',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('custom boat covers (UV-stabilised acrylic)',) vs ('make and fit custom boat covers',); and 25 more
- **oodb-15**: `quote_number` gold ('TU-Q-1288',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `line_items[2].description` gold <missing> vs ('order',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; `line_items[2].unit_price` gold <missing> vs not_stated; and 10 more
- **oodb-16**: `quote_number` gold ('PVS-04417',) vs ('044',); `currency` gold ('NZD',) vs not_stated; `subtotal` gold ('1819.20',) vs not_stated; `total` gold ('2092.08',) vs ('1819.20',); `gst.amount` gold ('272.88',) vs ('88.00',)
- **oodb-17**: `subtotal` gold ('7190.00',) vs not_stated; `total` gold ('8268.50',) vs not_stated; `payment_terms` gold ('10% deposit, then each stage invoiced on completion, due within 5 working days',) vs ('deposit, then each stage invoiced on completion, due within 5 working days',); `gst.rate` gold not_stated vs ('10',); `line_items[0].description` gold ('Stage 1 – Deck framing and decking (lump sum)',) vs ('Deck and pergola',); `line_items[0].line_total` gold ('5400.00',) vs not_stated; and 36 more
- **oodb-18**: `supplier` gold ('Flat White Roasters',) vs ('from Flat White Roasters',); `payment_terms` gold ('pay by the 20th',) vs ('account, pay by',); `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('1kg house blend beans',) vs ('25 x 1kg house blend beans',); `line_items[0].quantity` gold ('25',) vs not_stated; `line_items[1].description` gold ('1L oat milk',) vs ('25 x 1L oat milk',); and 1 more
- **oodb-19**: `validity` gold ('2026-12-31',) vs not_stated; `line_items[3].description` gold <missing> vs ('se',); `line_items[3].quantity` gold <missing> vs not_stated; `line_items[3].unit` gold <missing> vs not_stated; `line_items[3].unit_price` gold <missing> vs not_stated; `line_items[3].discount` gold <missing> vs not_stated; and 1 more
- **oodb-20**: `quote_number` gold ('MVH/Q/26/1204',) vs ('H/Q/26/1204',); `validity` gold ('P60D',) vs not_stated; `payment_terms` gold ('50% with purchase order, 50% within 30 days of delivery',) vs ('with purchase order, 50% within 30 days of delivery',); `gst.rate` gold not_stated vs ('50',); `line_items[0].unit_price` gold ('1450.00',) vs not_stated; `line_items[1].unit_price` gold ('120.00',) vs not_stated; and 4 more
- **oodb-21**: `payment_terms` gold ('deposit rm500 to book the date; balance on the event day',) vs ('500 to book the date; balance on the event day',); `line_items[1].description` gold ('Photo albums, 30 pages',) vs ('Photo albums, 30',); `line_items[1].unit` gold ('set',) vs not_stated; `line_items[2].description` gold <missing> vs ('Year-end promo',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 5 more
- **oodb-22**: `payment_terms` gold ('bayaran tunai semasa penghantaran (cash upon delivery)',) vs ('delivery',); `line_items[2].description` gold <missing> vs ('upon',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; `line_items[2].unit_price` gold <missing> vs not_stated; `line_items[2].discount` gold <missing> vs not_stated; and 1 more
- **oodb-23**: `quote_number` gold ('TH-SCP-0451',) vs not_stated; `subtotal` gold not_stated vs ('11400.00',); `total` gold ('11400.00',) vs not_stated; `payment_terms` gold ('net 45 days from invoice',) vs ('45 days from invoice',); `line_items[0].description` gold ('Annual overhaul of hydraulic press line (lump sum)',) vs ('Annual overhaul of hydraulic press line',); `line_items[0].unit` gold not_stated vs ('lot',); and 6 more
- **oodb-24**: `quote_number` gold ('PS-7719',) vs not_stated; `payment_terms` gold ('payment is due 14 days after delivery',) vs ('after',)
- **oodb-25**: `currency` gold ('USD',) vs not_stated; `validity` gold ('2026-12-31',) vs not_stated
- **oodb-26**: `payment_terms` gold ('50% at kickoff, 50% on delivery, net 15',) vs not_stated; `line_items[2].description` gold <missing> vs ('Billing',); `line_items[2].quantity` gold <missing> vs ('50',); `line_items[2].unit` gold <missing> vs not_stated; `line_items[2].unit_price` gold <missing> vs not_stated; `line_items[2].discount` gold <missing> vs not_stated; and 13 more
- **oodb-27**: `quote_number` gold ('BPS-3310',) vs ('33',); `payment_terms` gold ('payment required in full before printing',) vs ('in',)
- **oodb-28** (schema-invalid): `quote_number` gold ('SMS-Q-90314',) vs ('Q-90',); `payment_terms` gold ('net 30, subject to credit approval',) vs ('net 30, subject to credit',); `line_items[0].discount` gold ('amount', '150.00') vs ('amount', '-150.00')
- **oodb-29**: `supplier` gold ('Petal & Stem Floral Design',) vs ('Petal & Stem',); `quote_number` gold ('PS-1207',) vs ('-1207',); `total` gold ('2405.00',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('a 25% non-refundable retainer holds your date, with the remaining balance due two weeks before the wedding',) vs not_stated; `gst.rate` gold not_stated vs ('25',); and 22 more
- **oodb-30**: `payment_terms` gold ('progress billing monthly; 5% retainage released at substantial completion',) vs not_stated; `gst.rate` gold not_stated vs ('5',); `line_items[0].description` gold ('Base bid – tear-off and new TPO membrane (lump sum)',) vs ('Base bid – tear-off and new TPO membrane',); `line_items[0].unit` gold not_stated vs ('lot',); `line_items[1].description` gold ('Insulation upgrade to R-30 (lump sum)',) vs ('Insulation upgrade to R-30',); `line_items[1].unit` gold not_stated vs ('lot',); and 18 more

</details>

<details><summary>Student: generative (v2 data, live demo): 30 of 30 documents not exact</summary>

- **oodb-01** (schema-invalid): `supplier` gold ('Brightwave Aircon Services',) vs ('Kelvin (Brightwave Aircon Services)',); `quote_number` gold ('BWA-2212',) vs not_stated; `subtotal` gold ('2875.00',) vs not_stated; `total` gold ('3133.75',) vs not_stated; `validity` gold ('P14D',) vs ('2026-12-31',); `payment_terms` gold ('pay by paynow after installation',) vs not_stated; and 23 more
- **oodb-02**: `date` gold ('2026-12-01',) vs ('2026-12-19',); `subtotal` gold ('1034.00',) vs not_stated; `validity` gold not_stated vs ('P7D',); `payment_terms` gold ('30% deposit to confirm, remainder on the event day',) vs not_stated; `line_items[0].description` gold ('Buffet set B (min. 40 pax)',) vs ('Buffet set B',); `line_items[2].quantity` gold ('1',) vs not_stated; and 4 more
- **oodb-03**: `payment_terms` gold ('payment within 30 days of invoice date',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[0].line_total` gold ('1152.00',) vs ('-1152.00',); `line_items[1].unit` gold not_stated vs ('each',)
- **oodb-04**: `payment_terms` gold ('progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `gst.rate` gold ('9',) vs not_stated; `gst.amount` gold ('456.61',) vs ('9.00',); `line_items[0].quantity` gold ('1',) vs not_stated; `line_items[0].unit_price` gold not_stated vs ('3850.00',); and 1 more
- **oodb-05** (schema-invalid): `total` gold ('626.75',) vs not_stated
- **oodb-06**: `payment_terms` gold ('full payment 3 days before the event',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `discounts[0].amount` gold ('120.00',) vs ('-120.00',)
- **oodb-07**: `payment_terms` gold ('payment due on completion, by bank transfer',) vs not_stated; `line_items[0].description` gold ('Supply and install 1.8m Colorbond fence',) vs ('Colorbond fence',); `line_items[2].unit_price` gold not_stated vs ('480.00',)
- **oodb-08**: `quote_number` gold ('QTE-889021',) vs ('Quote QTE-889021',); `date` gold ('2026-12-02',) vs not_stated; `payment_terms` gold ('pay by credit card or paypal at checkout',) vs not_stated; `line_items[0].description` gold ('Ergonomic mesh task chair (black)',) vs ('Ergonomic mesh task chair',); `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',)
- **oodb-09**: `supplier` gold ('Gumleaf Arborists Pty Ltd',) vs ('Gumleaf Arborists',); `subtotal` gold ('3030.00',) vs not_stated; `payment_terms` gold ('invoice is payable 7 days from the job date',) vs not_stated; `line_items[0].description` gold ('Crew of two with climbing gear',) vs ('Crowd of two with climbing gear',); `line_items[1].quantity` gold not_stated vs ('720',); `line_items[1].unit` gold not_stated vs ('lot',)
- **oodb-10**: `quote_number` gold ('TQ-55219',) vs ('TT-9012',); `discounts[0].amount` gold ('53.13',) vs ('-53.13',)
- **oodb-11**: `currency` gold ('AUD',) vs not_stated
- **oodb-12**: `date` gold ('2026-11-30',) vs not_stated; `subtotal` gold ('5840.00',) vs not_stated; `payment_terms` gold ('a $500 deposit secures your install date, with the balance due on commissioning',) vs not_stated; `gst.amount` gold ('584.00',) vs ('58.00',); `line_items[0].description` gold ('10kWh home battery modules',) vs ('Battery upgrade quote',); `line_items[0].quantity` gold ('2',) vs not_stated; and 8 more
- **oodb-13**: `payment_terms` gold ('payment on completion of the job',) vs not_stated; `line_items[0].description` gold ('Native hedge planting — griselinia 1.5L',) vs ('Native hedge planting',); `line_items[2].unit_price` gold not_stated vs ('350.00',)
- **oodb-14** (no output): `supplier` gold ('Harbourside Canvas Co.',) vs <missing>; `quote_number` gold ('HC-2311',) vs <missing>; `date` gold ('2026-12-02',) vs <missing>; `currency` gold ('NZD',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('6780.00',) vs <missing>; and 11 more
- **oodb-15**: `quote_number` gold ('TU-Q-1288',) vs ('QUOTE TU-Q-1288',); `date` gold ('2026-12-03',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `discounts[0].description` gold ('Bulk order discount (10%)',) vs ('Subtotal discount 10%',); `discounts[0].amount` gold ('241.40',) vs ('-241.40',)
- **oodb-16** (no output): `supplier` gold ('PUKEKO VET SUPPLIES',) vs <missing>; `quote_number` gold ('PVS-04417',) vs <missing>; `date` gold ('2026-12-01',) vs <missing>; `currency` gold ('NZD',) vs <missing>; `subtotal` gold ('1819.20',) vs <missing>; `total` gold ('2092.08',) vs <missing>; and 23 more
- **oodb-17** (no output): `supplier` gold ('Ironsand Builders Ltd',) vs <missing>; `quote_number` gold ('IB-FP-0332',) vs <missing>; `date` gold ('2026-12-04',) vs <missing>; `currency` gold not_stated vs <missing>; `subtotal` gold ('7190.00',) vs <missing>; `total` gold ('8268.50',) vs <missing>; and 23 more
- **oodb-18**: `supplier` gold ('Flat White Roasters',) vs ('Aroha, Ltd.',); `payment_terms` gold ('pay by the 20th',) vs ('the 20th',); `gst.treatment` gold inclusive vs exclusive; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',)
- **oodb-19**: `payment_terms` gold ('30 hari / days',) vs ('30 hour',); `line_items[2].quantity` gold ('1',) vs not_stated
- **oodb-20** (no output): `supplier` gold ('Medivance Healthcare (M) Sdn. Bhd.',) vs <missing>; `quote_number` gold ('MVH/Q/26/1204',) vs <missing>; `date` gold ('2026-12-03',) vs <missing>; `currency` gold ('MYR',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('12512.00',) vs <missing>; and 17 more
- **oodb-21**: `date` gold ('2026-11-30',) vs not_stated; `payment_terms` gold ('deposit rm500 to book the date; balance on the event day',) vs not_stated; `discounts[0].description` gold ('Year-end promo',) vs <missing>; `discounts[0].kind` gold amount vs <missing>; `discounts[0].rate` gold not_stated vs <missing>; `discounts[0].amount` gold ('200.00',) vs <missing>
- **oodb-22**: `total` gold ('2310.00',) vs not_stated; `payment_terms` gold ('bayaran tunai semasa penghantaran (cash upon delivery)',) vs not_stated; `line_items[0].description` gold ('Baju korporat (corporate shirt), embroidered logo',) vs ('Koronat korporat (corporate shirt), embroidered logo',)
- **oodb-23** (no output): `supplier` gold ('TEKNO HIDRAULIK SDN BHD',) vs <missing>; `quote_number` gold ('TH-SCP-0451',) vs <missing>; `date` gold ('2026-12-02',) vs <missing>; `currency` gold ('MYR',) vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('11400.00',) vs <missing>; and 17 more
- **oodb-24**: `date` gold ('2026-12-01',) vs not_stated; `payment_terms` gold ('payment is due 14 days after delivery',) vs not_stated; `line_items[2].unit_price` gold not_stated vs ('180.00',)
- **oodb-25**: `payment_terms` gold ('due upon receipt',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',)
- **oodb-26** (no output): `supplier` gold ('Lakeshore Data Consulting LLC',) vs <missing>; `quote_number` gold ('LDC-2026-58',) vs <missing>; `date` gold ('2026-12-02',) vs <missing>; `currency` gold not_stated vs <missing>; `subtotal` gold ('6925.00',) vs <missing>; `total` gold ('6578.75',) vs <missing>; and 21 more
- **oodb-27** (schema-invalid): `quote_number` gold ('BPS-3310',) vs ('Quote BPS-3310',); `date` gold ('2026-12-01',) vs not_stated; `payment_terms` gold ('payment required in full before printing',) vs not_stated; `line_items[0].unit` gold not_stated vs ('each',); `line_items[1].unit` gold not_stated vs ('each',); `line_items[2].unit` gold not_stated vs ('amount',)
- **oodb-28** (schema-invalid): `line_items[0].description` gold ('Rooftop unit, 5-ton, gas/electric',) vs ('Rooftop unit, 5-tonne gas/electric',); `line_items[0].discount` gold ('amount', '150.00') vs ('amount', '-150.00')
- **oodb-29** (no output): `supplier` gold ('Petal & Stem Floral Design',) vs <missing>; `quote_number` gold ('PS-1207',) vs <missing>; `date` gold ('2026-11-30',) vs <missing>; `currency` gold not_stated vs <missing>; `subtotal` gold not_stated vs <missing>; `total` gold ('2405.00',) vs <missing>; and 17 more
- **oodb-30**: `payment_terms` gold ('progress billing monthly; 5% retainage released at substantial completion',) vs not_stated; `line_items[0].description` gold ('Base bid – tear-off and new TPO membrane (lump sum)',) vs ('Tear-off and new TPO membrane',); `line_items[0].unit` gold not_stated vs ('lot',); `line_items[1].description` gold ('Insulation upgrade to R-30 (lump sum)',) vs ('Insulation upgrade to R-30',); `line_items[1].quantity` gold not_stated vs ('3200',); `line_items[1].unit` gold not_stated vs ('l',); and 2 more

</details>

<details><summary>Student: encoder tagger (v4 data, live demo): 30 of 30 documents not exact</summary>

- **oodb-01** (schema-invalid): `supplier` gold ('Brightwave Aircon Services',) vs not_stated; `quote_number` gold ('BWA-2212',) vs ('2212',); `date` gold ('2026-12-02',) vs not_stated; `subtotal` gold ('2875.00',) vs not_stated; `total` gold ('3133.75',) vs not_stated; `payment_terms` gold ('pay by paynow after installation',) vs ('pay by paynow after installation ok',); and 33 more
- **oodb-02**: `date` gold ('2026-12-01',) vs ('2026-12-19',); `subtotal` gold ('1034.00',) vs not_stated; `total` gold ('1070.71',) vs not_stated; `payment_terms` gold ('30% deposit to confirm, remainder on the event day',) vs ('confirm 7 days before the event. 30% deposit to confirm, remainder on the event day',); `gst.rate` gold ('9',) vs ('5',); `line_items[0].description` gold ('Buffet set B (min. 40 pax)',) vs ('Buffet set B (min. 40',); and 28 more
- **oodb-03**: `currency` gold ('SGD',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `payment_terms` gold ('payment within 30 days of invoice date',) vs ('payment within 30 days of invoice date. prices exclude onsite configuration',); `line_items[2].description` gold <missing> vs ('on',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; and 3 more
- **oodb-04** (schema-invalid): `quote_number` gold ('HRI/2026/118',) vs ('RI/2026/118',); `payment_terms` gold ('progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover',) vs ('40% on signing, 50% on carpentry delivery, 10% on handover',); `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('Kitchen cabinet package (top and bottom, quartz top)',) vs ('Kitchen cabinet package',); `line_items[0].quantity` gold ('1',) vs not_stated; `line_items[0].unit` gold ('set',) vs not_stated; and 11 more
- **oodb-05**: `quote_number` gold ('IDP 30881',) vs ('30881',); `total` gold ('626.75',) vs not_stated; `payment_terms` gold not_stated vs ('proof will be emailed for approval',); `gst.amount` gold ('51.75',) vs ('75.00',); `line_items[0].quantity` gold ('150',) vs not_stated; `line_items[0].unit` gold ('box',) vs not_stated; and 37 more
- **oodb-06**: `supplier` gold ('STAGEPOINT EVENTS PTE LTD',) vs ('STAGEPOINT EVENTS PTE LTD —',); `discounts[0].amount` gold ('120.00',) vs ('-120.00',)
- **oodb-07**: `supplier` gold ('Boundary Line Fencing',) vs ('Boundary Line Fencing —',); `quote_number` gold ('BLF-1046',) vs ('F-1046',)
- **oodb-08**: `supplier` gold ('Southern Cross Office Supply',) vs ('Cross Office',); `quote_number` gold ('QTE-889021',) vs ('-889021',); `date` gold ('2026-12-02',) vs not_stated; `currency` gold ('AUD',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('Ergonomic mesh task chair (black)',) vs ('Ergonomic mesh task chair',); and 12 more
- **oodb-09**: `supplier` gold ('Gumleaf Arborists Pty Ltd',) vs ('Ar',); `total` gold ('3333.00',) vs not_stated
- **oodb-10**: `quote_number` gold ('TQ-55219',) vs not_stated; `subtotal` gold ('1771.00',) vs not_stated; `total` gold ('1889.66',) vs ('1771.00',); `discounts[0].amount` gold ('53.13',) vs ('-53.13',)
- **oodb-11**: `quote_number` gold ('KRE-P-2026-311',) vs ('RE-P-2026-',); `currency` gold ('AUD',) vs not_stated
- **oodb-12**: `total` gold ('6424.00',) vs not_stated; `payment_terms` gold ('a $500 deposit secures your install date, with the balance due on commissioning',) vs ('eligible for a state battery rebate',); `gst.amount` gold ('584.00',) vs not_stated; `line_items[0].description` gold ('10kWh home battery modules',) vs ('Battery upgrade quote',); `line_items[0].quantity` gold ('2',) vs not_stated; `line_items[0].unit_price` gold ('2450.00',) vs not_stated; and 16 more
- **oodb-13**: `line_items[0].description` gold ('Native hedge planting — griselinia 1.5L',) vs ('Native hedge planting',); `line_items[0].quantity` gold ('36',) vs not_stated; `line_items[0].unit` gold ('each',) vs not_stated; `line_items[0].unit_price` gold ('48.50',) vs not_stated; `line_items[0].line_total` gold ('1746.00',) vs not_stated; `line_items[1].description` gold ('Bark mulch, bagged',) vs ('griselinia 1.5L',); and 15 more
- **oodb-14**: `quote_number` gold ('HC-2311',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `subtotal` gold not_stated vs ('6780.00',); `total` gold ('6780.00',) vs not_stated; `gst.treatment` gold inclusive vs exclusive; `line_items[0].description` gold ('custom boat covers (UV-stabilised acrylic)',) vs ('make and fit custom boat covers',); and 9 more
- **oodb-15**: `supplier` gold ('Tūī Uniforms Ltd',) vs ('Tūī Uniforms Ltd —',); `quote_number` gold ('TU-Q-1288',) vs ('Q-1288',); `date` gold ('2026-12-03',) vs not_stated; `currency` gold ('NZD',) vs not_stated; `gst.rate` gold ('15',) vs not_stated; `discounts[0].description` gold ('Bulk order discount (10%)',) vs ('Bulk order discount',); and 7 more
- **oodb-16**: `quote_number` gold ('PVS-04417',) vs ('04417',); `currency` gold ('NZD',) vs not_stated; `subtotal` gold ('1819.20',) vs not_stated; `total` gold ('2092.08',) vs ('1819.20',)
- **oodb-17**: `subtotal` gold ('7190.00',) vs not_stated; `validity` gold ('2027-01-31',) vs not_stated; `gst.amount` gold ('1078.50',) vs ('190.00',); `line_items[0].description` gold ('Stage 1 – Deck framing and decking (lump sum)',) vs ('Deck and pergola',); `line_items[0].line_total` gold ('5400.00',) vs not_stated; `line_items[1].description` gold ('Stage 2 – Pergola with polycarbonate roof (lump sum)',) vs ('Deck framing and decking',); and 13 more
- **oodb-18**: `supplier` gold ('Flat White Roasters',) vs ('White Roasters',); `payment_terms` gold ('pay by the 20th',) vs ('usual account, pay by the 20th',); `gst.treatment` gold inclusive vs exclusive; `line_items[1].description` gold ('1L oat milk',) vs ('1',); `line_items[1].unit` gold not_stated vs ('l',); `line_items[1].unit_price` gold ('7.40',) vs not_stated; and 7 more
- **oodb-19**: `validity` gold ('2026-12-31',) vs not_stated; `payment_terms` gold ('30 hari / days',) vs ('30 hari',); `line_items[0].line_total` gold ('1900.00',) vs not_stated; `line_items[3].description` gold <missing> vs ('oh bay',); `line_items[3].quantity` gold <missing> vs not_stated; `line_items[3].unit` gold <missing> vs not_stated; and 9 more
- **oodb-20**: `payment_terms` gold ('50% with purchase order, 50% within 30 days of delivery',) vs ('delivery 3-4 weeks',)
- **oodb-21**: `quote_number` gold ('LS-0921',) vs ('K',); `validity` gold ('P14D',) vs not_stated; `line_items[2].description` gold <missing> vs ('end promo',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; `line_items[2].unit_price` gold <missing> vs not_stated; and 6 more
- **oodb-22**: `total` gold ('2310.00',) vs not_stated; `payment_terms` gold ('bayaran tunai semasa penghantaran (cash upon delivery)',) vs ('bayaran tunai semasa penghantaran (cash upon delivery',); `line_items[2].description` gold <missing> vs ('aran tunai semasa penghantaran',); `line_items[2].quantity` gold <missing> vs not_stated; `line_items[2].unit` gold <missing> vs not_stated; `line_items[2].unit_price` gold <missing> vs not_stated; and 2 more
- **oodb-23**: `quote_number` gold ('TH-SCP-0451',) vs ('P-045',); `subtotal` gold not_stated vs ('11.00',); `total` gold ('11400.00',) vs not_stated; `line_items[0].description` gold ('Annual overhaul of hydraulic press line (lump sum)',) vs ('Annual overhaul of hydraulic press line',); `line_items[0].unit` gold not_stated vs ('lot',)
- **oodb-24**: `quote_number` gold ('PS-7719',) vs not_stated
- **oodb-25**: `quote_number` gold ('CP-SQ-20461',) vs not_stated; `currency` gold ('USD',) vs not_stated; `validity` gold ('2026-12-31',) vs not_stated
- **oodb-26**: `validity` gold ('2027-01-15',) vs not_stated
- **oodb-27**: `quote_number` gold ('BPS-3310',) vs not_stated; `date` gold ('2026-12-01',) vs not_stated; `line_items[1].description` gold ('Envelopes, #10 printed',) vs ('Envelopes,',); `line_items[1].quantity` gold ('250',) vs ('10',); `line_items[1].unit_price` gold ('0.62',) vs not_stated; `line_items[1].line_total` gold ('155.00',) vs not_stated; and 10 more
- **oodb-28** (schema-invalid): `quote_number` gold ('SMS-Q-90314',) vs ('-Q-90314',); `payment_terms` gold ('net 30, subject to credit approval',) vs ('freight included. terms: net 30, subject to credit approval',); `line_items[0].discount` gold ('amount', '150.00') vs ('amount', '-150.00')
- **oodb-29** (schema-invalid): `supplier` gold ('Petal & Stem Floral Design',) vs ('em',); `quote_number` gold ('PS-1207',) vs ('1207',); `total` gold ('2405.00',) vs not_stated; `validity` gold ('P30D',) vs not_stated; `line_items[0].description` gold ('centerpieces',) vs ('create',); `line_items[0].unit_price` gold ('87.50',) vs not_stated; and 11 more
- **oodb-30**: `line_items[0].description` gold ('Base bid – tear-off and new TPO membrane (lump sum)',) vs ('Base bid – tear-off and new TPO membrane',); `line_items[0].unit` gold not_stated vs ('lot',); `line_items[1].description` gold ('Insulation upgrade to R-30 (lump sum)',) vs ('Insulation upgrade to R-30',); `line_items[1].unit` gold not_stated vs ('lot',); `line_items[3].description` gold <missing> vs ('ter',); `line_items[3].quantity` gold <missing> vs not_stated; and 4 more

</details>

### Hand-written seeds (5 documents)

| Model | Per-field exact match | Line-item F1 | Arithmetic agrees with gold | Whole document exact | Latency per doc (CPU) |
|---|---|---|---|---|---|
| Teacher: Claude Haiku (pilot run) | 156/157 (99.4%) | 1.000 | 5/5 (100.0%) | 3/5 (60.0%) | not measured |
| Student: encoder tagger (v1 data) | 108/193 (56.0%) | 0.800 | 4/5 (80.0%) | 1/5 (20.0%) | 58 ms median |
| Student: generative (v1 data) | 80/157 (51.0%) | 0.615 | 2/5 (40.0%) | 1/5 (20.0%) | 14.9 s median |
| Student: encoder tagger (v2 data) | 127/193 (65.8%) | 0.800 | 4/5 (80.0%) | 2/5 (40.0%) | 49 ms median |
| Student: generative (v2 data, live demo) | 152/157 (96.8%) | 0.882 | 3/5 (60.0%) | 1/5 (20.0%) | 12.8 s median |
| Student: encoder tagger (v4 data, live demo) | 124/187 (66.3%) | 0.769 | 4/5 (80.0%) | 1/5 (20.0%) | 76 ms median |

Whole-document exact by locale:

| Locale | n | Teacher: Claude Haiku (pilot run) | Student: encoder tagger (v1 data) | Student: generative (v1 data) | Student: encoder tagger (v2 data) | Student: generative (v2 data, live demo) | Student: encoder tagger (v4 data, live demo) |
|---|---|---|---|---|---|---|---|
| AU | 1 | 1/1 (100.0%) | 0/1 (0.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| MY | 1 | 1/1 (100.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) |
| NZ | 1 | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) |
| SG | 1 | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) |
| US | 1 | 1/1 (100.0%) | 1/1 (100.0%) | 0/1 (0.0%) | 1/1 (100.0%) | 0/1 (0.0%) | 0/1 (0.0%) |

<details><summary>Teacher: Claude Haiku (pilot run): 2 of 5 documents not exact</summary>

- **seed-01**: `discounts[0].description` gold ('5% project disount',) vs ('Less 5% project disount',)
- **seed-05**: `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs ('account terms are the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',)

</details>

<details><summary>Student: encoder tagger (v1 data): 4 of 5 documents not exact</summary>

- **seed-01**: `quote_number` gold ('KLH-Q-26-0417',) vs ('M9-0000417-X',); `validity` gold ('P14D',) vs not_stated; `payment_terms` gold ('net 30 days',) vs ('from',); `line_items[0].description` gold ('Cordless drill 18V, 2 batteries',) vs (')',); `line_items[0].quantity` gold ('2',) vs not_stated; `line_items[0].unit` gold ('each',) vs not_stated; and 19 more
- **seed-02**: `gst.treatment` gold exclusive vs not_charged
- **seed-03**: `payment_terms` gold not_stated vs ('stock',); `line_items[0].description` gold ('Galvinised pipe 25mm x 6m',) vs ('fittings',); `line_items[0].quantity` gold ('40',) vs not_stated; `line_items[0].unit` gold ('length',) vs not_stated; `line_items[0].unit_price` gold ('38.50',) vs not_stated; `line_items[0].line_total` gold ('1540.00',) vs not_stated; and 17 more
- **seed-05**: `quote_number` gold not_stated vs ('09',); `date` gold ('2026-10-20',) vs not_stated; `validity` gold ('2026-10-31',) vs not_stated; `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs ('account',); `line_items[0].description` gold ('H3.2 treated pine 90x45 in 4.8m lengths',) vs ('ing',); `line_items[0].quantity` gold ('24',) vs not_stated; and 31 more

</details>

<details><summary>Student: generative (v1 data): 4 of 5 documents not exact</summary>

- **seed-01** (no output): `supplier` gold ('KESTREL LANE HARDWARE PTE. LTD.',) vs <missing>; `quote_number` gold ('KLH-Q-26-0417',) vs <missing>; `date` gold ('2026-10-18',) vs <missing>; `currency` gold ('SGD',) vs <missing>; `subtotal` gold ('494.90',) vs <missing>; `total` gold ('470.15',) vs <missing>; and 27 more
- **seed-03**: `supplier` gold ('Sri Kenanga Trading',) vs ('Lim W.K.',); `subtotal` gold not_stated vs ('1669.00',); `total` gold ('1669.00',) vs not_stated
- **seed-04** (no output): `supplier` gold ('HARROWGATE INSTRUMENTS INC.',) vs <missing>; `quote_number` gold ('HI-26-1015-B',) vs <missing>; `date` gold ('2026-10-15',) vs <missing>; `currency` gold ('USD',) vs <missing>; `subtotal` gold ('609.00',) vs <missing>; `total` gold ('609.00',) vs <missing>; and 35 more
- **seed-05** (schema-invalid): `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs ('20th of the month following',); `gst.treatment` gold exclusive vs not_stated; `line_items[1].description` gold ('decking screws',) vs ('Decking screws, three boxes (200 per box) at 14.90 a box',); `line_items[1].quantity` gold ('3',) vs ('44.70',)

</details>

<details><summary>Student: encoder tagger (v2 data): 3 of 5 documents not exact</summary>

- **seed-01**: `quote_number` gold ('KLH-Q-26-0417',) vs ('0142',); `total` gold ('470.15',) vs ('6.00',); `payment_terms` gold ('net 30 days',) vs not_stated; `discounts[0].description` gold ('5% project disount',) vs ('Less 5% project disount',)
- **seed-03**: `supplier` gold ('Sri Kenanga Trading',) vs ('.',); `validity` gold not_stated vs ('P3D',); `line_items[0].description` gold ('Galvinised pipe 25mm x 6m',) vs ('pipe',); `line_items[0].quantity` gold ('40',) vs not_stated; `line_items[0].unit` gold ('length',) vs not_stated; `line_items[0].unit_price` gold ('38.50',) vs not_stated; and 28 more
- **seed-05**: `line_items[0].description` gold ('H3.2 treated pine 90x45 in 4.8m lengths',) vs ('decking job',); `line_items[0].quantity` gold ('24',) vs not_stated; `line_items[0].unit` gold ('length',) vs not_stated; `line_items[0].unit_price` gold ('11.60',) vs not_stated; `line_items[0].line_total` gold ('278.40',) vs not_stated; `line_items[1].description` gold ('decking screws',) vs ('the deck',); and 27 more

</details>

<details><summary>Student: generative (v2 data, live demo): 4 of 5 documents not exact</summary>

- **seed-01**: `discounts[0].description` gold ('5% project disount',) vs ('Less 5% project disount',)
- **seed-03**: `supplier` gold ('Sri Kenanga Trading',) vs ('Lim W.K.',)
- **seed-04** (schema-invalid): `line_items[4].unit` gold not_stated vs ('45.00',)
- **seed-05**: `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs ('the 20th of the month following',); `line_items[1].description` gold ('decking screws',) vs ('Decking screws, three boxes',); `line_items[1].quantity` gold ('3',) vs ('200',)

</details>

<details><summary>Student: encoder tagger (v4 data, live demo): 4 of 5 documents not exact</summary>

- **seed-01**: `quote_number` gold ('KLH-Q-26-0417',) vs ('M9-0000417-X',); `validity` gold ('P14D',) vs not_stated; `line_items[3].description` gold <missing> vs ('project dis',); `line_items[3].quantity` gold <missing> vs not_stated; `line_items[3].unit` gold <missing> vs not_stated; `line_items[3].unit_price` gold <missing> vs not_stated; and 8 more
- **seed-03**: `payment_terms` gold not_stated vs ('subject to change w/o notice. stock ready, can deliver within 3',); `line_items[0].description` gold ('Galvinised pipe 25mm x 6m',) vs ('fittings',); `line_items[0].quantity` gold ('40',) vs not_stated; `line_items[0].unit` gold ('length',) vs not_stated; `line_items[0].unit_price` gold ('38.50',) vs not_stated; `line_items[0].line_total` gold ('1540.00',) vs not_stated; and 11 more
- **seed-04**: `line_items[4].description` gold ('Freight (DHL Express)',) vs ('Freight (',); `line_items[4].quantity` gold ('1',) vs not_stated; `line_items[4].unit_price` gold ('45.00',) vs not_stated; `line_items[4].line_total` gold ('45.00',) vs not_stated; `line_items[5].description` gold <missing> vs ('HL Express)',); `line_items[5].quantity` gold <missing> vs ('1',); and 4 more
- **seed-05**: `subtotal` gold ('388.10',) vs not_stated; `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs ('account terms are the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',); `line_items[0].description` gold ('H3.2 treated pine 90x45 in 4.8m lengths',) vs ('the deck',); `line_items[0].quantity` gold ('24',) vs not_stated; `line_items[0].unit` gold ('length',) vs not_stated; `line_items[0].unit_price` gold ('11.60',) vs not_stated; and 22 more

</details>
<!-- ood:end -->

## What it shows

Scored 2026-11-10 by run [42787629414](https://github.com/Chi944/quote-distill/actions/runs/42787629414), using the same ONNX files the demo loads.

- **Both students fail off the generator's layouts.** Neither gets a single one of the 30 documents fully right (0/30 each), against 299/300 and 278/300 on the in-distribution test set. Per-field exact match falls to 565/888 (63.6%) for the tagger and 450/780 (57.7%) for the generative model.
- **The tagger keeps the header and loses the rows.** It finds the date in 30/30 and the total in 24/30, but line-item F1 is 0.452 (38 of 75 gold lines found exactly) and it leaves 101 stated values as not stated. Payment terms are right in only 4/30, because the new wordings don't look like the generator's.
- **The generative model breaks its output.** 21/30 outputs parse as JSON and 15/30 are schema-valid. When it does answer, it invents a value where the document has none in 11/156 cases (the tagger in 15/156).
- **Seeds agree.** On the 5 hand-written seeds the teacher gets 156/157 fields (99.4%) and 3/5 documents, the tagger 1/5 and the generative model 1/5.

**After retraining on generator v2.** The v2 students were scored the same way by runs [42958671532](https://github.com/Chi944/quote-distill/actions/runs/42958671532) (tagger) and [43562870507](https://github.com/Chi944/quote-distill/actions/runs/43562870507) (generative), so their latency comes from different runners. Each now gets 1/30 documents fully right. Per-field exact rises to 619/876 (70.7%) for the tagger (615/876 before the payment-terms decoder fix of 2026-12-07) and 570/780 (73.1%) for the generative model, and on the 5 seeds the generative model gets 152/157 fields. Payment terms is still the weakest field for both. Details are in [generator-v2.md](generator-v2.md#results).

The in-distribution scores measure how well the students copy the generator, not how well they read quotations. The way to improve them is to train on more varied synthetic layouts and wording ([generator-v2.md](generator-v2.md)), then score on this frozen set again. Don't add these 30 documents to training, or the check stops meaning anything.
