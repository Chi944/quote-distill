# tagger student

Documents: 30

| Measure | Result |
|---|---|
| Parsed as JSON | 30/30 (100.0%) |
| Schema-valid | 30/30 (100.0%) |
| Critical fields exact | 216/270 (80.0%) |
| Line items: precision / recall / F1 | 55/94 (58.5%) / 55/75 (73.3%) / 0.651 |
| Document discounts: precision / recall / F1 | 4/8 (50.0%) / 4/6 (66.7%) / 0.571 |
| Invented values (gold not_stated, predicted stated) | 4/156 (2.6%) |
| Omitted values (gold stated, predicted not_stated) | 93 |
| Arithmetic agrees with gold | 27/30 (90.0%) |
| Arithmetic internally consistent | 27/30 (90.0%) |
| Whole document exact | 3/30 (10.0%) |

| Field | Exact |
|---|---|
| supplier | 27/30 (90.0%) |
| quote_number | 15/30 (50.0%) |
| date | 29/30 (96.7%) |
| currency | 18/30 (60.0%) |
| subtotal | 22/30 (73.3%) |
| total | 25/30 (83.3%) |
| validity | 25/30 (83.3%) |
| payment_terms | 23/30 (76.7%) |
| gst.treatment | 25/30 (83.3%) |
| gst.rate | 28/30 (93.3%) |
| gst.amount | 27/30 (90.0%) |
| line.description (by position) | 55/94 (58.5%) |
| line.quantity (by position) | 52/94 (55.3%) |
| line.unit (by position) | 59/94 (62.8%) |
| line.unit_price (by position) | 55/94 (58.5%) |
| line.discount (by position) | 74/94 (78.7%) |
| line.line_total (by position) | 47/94 (50.0%) |

## Failing documents (27/30)

- **ood-01**: `quote_number` gold ('NVT/AV/2611-07',) vs predicted ('AV/2611-07',); `line_items[0].description` gold ('65-inch interactive display',) vs predicted ('meeting-room AV refresh',); `line_items[0].quantity` gold ('3',) vs predicted not_stated; `line_items[0].unit` gold ('each',) vs predicted not_stated; `line_items[0].unit_price` gold ('412.50',) vs predicted not_stated; `line_items[0].line_total` gold ('1237.50',) vs predicted not_stated; `line_items[1].description` gold ('one-time cabling and setup',) vs predicted ('of the 65-inch interactive display',); `line_items[1].quantity` gold ('1',) vs predicted ('3',); and 21 more
- **ood-03**: `supplier` gold ('Mintleaf Catering Supplies Pte. Ltd.',) vs predicted ('Mintleaf Catering Supplies Pte. Ltd. ;',); `quote_number` gold ('MCS-Q-0918',) vs predicted ('CS-Q-0918',); `validity` gold ('P14D',) vs predicted not_stated; `payment_terms` gold ('payment within 7 days of delivery',) vs predicted ('14 days. payment within 7 days of delivery',)
- **ood-04**: `subtotal` gold ('3260.00',) vs predicted not_stated
- **ood-05**: `supplier` gold ('Greenhook Garden Centre',) vs predicted not_stated; `payment_terms` gold ('cash on delivery',) vs predicted ('deliver sat. payment cash on delivery',)
- **ood-06**: `currency` gold ('SGD',) vs predicted not_stated; `gst.treatment` gold exclusive vs predicted inclusive; `gst.amount` gold ('318.15',) vs predicted ('15.00',); `line_items[0].line_total` gold ('2980.00',) vs predicted not_stated; `discounts[0].amount` gold ('200.00',) vs predicted ('-200.00',)
- **ood-07**: `quote_number` gold ('SEH-4471',) vs predicted ('222',); `currency` gold ('AUD',) vs predicted not_stated; `subtotal` gold ('1739.00',) vs predicted not_stated; `total` gold ('1912.90',) vs predicted ('1739.00',); `line_items[0].description` gold ('Supply and erect 6x12 m marquee',) vs predicted ('Mar',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit` gold ('day',) vs predicted not_stated; `line_items[0].unit_price` gold ('645.00',) vs predicted not_stated; and 17 more
- **ood-08**: `quote_number` gold ('Q-26-889',) vs predicted ('Q-26-',); `currency` gold ('AUD',) vs predicted not_stated
- **ood-09**: `validity` gold ('P45D',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `gst.rate` gold ('10',) vs predicted not_stated; `gst.amount` gold ('194.27',) vs predicted ('194.00',); `line_items[0].unit` gold not_stated vs predicted ('month',); `line_items[0].line_total` gold ('657.00',) vs predicted not_stated; `line_items[1].description` gold ('Install and commissioning',) vs predicted ('lease',); `line_items[1].quantity` gold ('1',) vs predicted not_stated; and 12 more
- **ood-10**: `currency` gold ('AUD',) vs predicted not_stated; `line_items[0].quantity` gold ('40',) vs predicted ('0',); `line_items[0].line_total` gold ('496.00',) vs predicted not_stated; `line_items[1].quantity` gold ('40',) vs predicted ('0',); `line_items[1].line_total` gold ('158.00',) vs predicted not_stated; `line_items[2].quantity` gold ('2',) vs predicted not_stated; `line_items[2].discount` gold not_stated vs predicted ('amount', '0.00'); `line_items[2].line_total` gold ('370.00',) vs predicted not_stated
- **ood-11**: `supplier` gold ('BLUEWREN MARINE ELECTRONICS PTY LTD',) vs predicted ('BLUEWREN MARINE ELECTRONICS PTY LTD — EXPORT QUOTATION',); `quote_number` gold ('BME-EX-2026-019',) vs predicted ('ME-EX-2026-019',); `gst.treatment` gold not_charged vs predicted inclusive
- **ood-12**: `quote_number` gold ('KCC-2210',) vs predicted not_stated; `currency` gold ('AUD',) vs predicted not_stated; `subtotal` gold ('519.00',) vs predicted not_stated; `total` gold ('570.90',) vs predicted not_stated; `line_items[0].quantity` gold ('5',) vs predicted not_stated; `line_items[0].unit` gold ('box',) vs predicted not_stated; `line_items[0].unit_price` gold ('74.90',) vs predicted not_stated; `line_items[0].line_total` gold ('374.50',) vs predicted not_stated; and 21 more
- **ood-13**: `subtotal` gold ('2639.00',) vs predicted not_stated; `gst.amount` gold ('395.85',) vs predicted ('2639.00',); `line_items[0].description` gold ('Stage 1 workshop facilitation',) vs predicted ('and fee',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit` gold ('day',) vs predicted not_stated; `line_items[0].unit_price` gold ('1125.00',) vs predicted not_stated; `line_items[0].line_total` gold ('2250.00',) vs predicted not_stated; `line_items[1].description` gold ('Travel and materials',) vs predicted ('Stage 1 workshop facilitation',); and 10 more
- **ood-14**: `quote_number` gold ('KK-3020',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `line_items[0].line_total` gold ('675.00',) vs predicted not_stated
- **ood-15**: `quote_number` gold ('TTS-6602',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated; `line_items[1].description` gold ('Fire warden refresher',) vs predicted ('site',); `line_items[1].quantity` gold ('8',) vs predicted not_stated; `line_items[1].unit_price` gold ('36.00',) vs predicted not_stated; `line_items[1].line_total` gold ('288.00',) vs predicted not_stated; `line_items[2].description` gold <missing> vs predicted ('Fire warden refresher',); `line_items[2].quantity` gold <missing> vs predicted ('8',); and 11 more
- **ood-16**: `currency` gold ('NZD',) vs predicted not_stated; `subtotal` gold ('528.00',) vs predicted not_stated; `total` gold ('607.20',) vs predicted ('528.00',); `gst.rate` gold ('15',) vs predicted not_stated; `line_items[0].description` gold ('Seedlings, flax (Phormium), 1 L pots',) vs predicted ('Seedlings, flax',); `line_items[0].quantity` gold ('120',) vs predicted not_stated; `line_items[0].unit` gold ('each',) vs predicted not_stated; `line_items[0].unit_price` gold ('2.35',) vs predicted not_stated; and 11 more
- **ood-17**: `quote_number` gold ('PS-2026-552',) vs predicted ('-2026-552',); `date` gold ('2026-11-06',) vs predicted not_stated
- **ood-18**: `quote_number` gold ('RVA-0087',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated; `line_items[0].line_total` gold ('1860.00',) vs predicted not_stated
- **ood-19**: `validity` gold ('2026-12-05',) vs predicted not_stated; `payment_terms` gold ('30 hari / 30 days',) vs predicted ('30 hari / 30',)
- **ood-20**: `quote_number` gold ('KIP/Q/2026/0778',) vs predicted ('Q/2026/0778',); `subtotal` gold ('4260.00',) vs predicted not_stated; `total` gold ('4110.00',) vs predicted ('4260.00',); `validity` gold ('P30D',) vs predicted not_stated; `payment_terms` gold ('30% with po, 70% before delivery',) vs predicted ('-6 weeks. validity 30 days. payment: 30% with po, 70% before delivery',)
- **ood-21**: `currency` gold ('MYR',) vs predicted not_stated
- **ood-23**: `line_items[0].line_total` gold ('282.00',) vs predicted not_stated
- **ood-24**: `quote_number` gold ('RSR/26/115',) vs predicted ('/',); `currency` gold ('MYR',) vs predicted not_stated; `line_items[0].description` gold ('Frame scaffold set (rental)',) vs predicted ('Frame scaffold set',); `line_items[0].quantity` gold ('3',) vs predicted not_stated; `line_items[0].unit` gold ('set',) vs predicted not_stated; `line_items[0].unit_price` gold ('980.00',) vs predicted ('26.00',); `line_items[0].line_total` gold ('2940.00',) vs predicted not_stated; `line_items[1].description` gold ('Safety netting roll (rental)',) vs predicted ('al)',); and 15 more
- **ood-25**: `subtotal` gold ('1768.92',) vs predicted not_stated; `total` gold ('1768.92',) vs predicted ('1.00',); `line_items[0].description` gold ('27" monitor, USB-C',) vs predicted ('monitor, USB-C',); `discounts[0].description` gold <missing> vs predicted not_stated; `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted ('1.00',)
- **ood-26**: `quote_number` gold ('PLF-77-2091',) vs predicted ('-77-2091',); `payment_terms` gold ('net 30',) vs predicted not_stated; `line_items[0].quantity` gold ('200',) vs predicted not_stated; `line_items[1].description` gold ('Wood screw #8 x 1-1/4, box of 100',) vs predicted ('Wood screw #',); `line_items[1].quantity` gold ('50',) vs predicted ('8',); `line_items[1].unit_price` gold ('3.15',) vs predicted not_stated; `line_items[1].line_total` gold ('157.50',) vs predicted not_stated; `line_items[2].description` gold ('Freight, LTL',) vs predicted ('x 1-1/4',); and 16 more
- **ood-27**: `subtotal` gold ('6420.00',) vs predicted not_stated; `validity` gold ('P45D',) vs predicted not_stated; `payment_terms` gold ('progress billing, net 15',) vs predicted ('bid may be withdrawn if not accepted within 45 days. payment: progress billing, net 15',); `line_items[0].description` gold ('Tear-off and re-roof, 30-yr shingle',) vs predicted ('Library',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit` gold ('lot',) vs predicted not_stated; `line_items[0].unit_price` gold ('2450.00',) vs predicted not_stated; `line_items[0].line_total` gold ('4900.00',) vs predicted not_stated; and 23 more
- **ood-29**: `quote_number` gold ('Q-2026-1187',) vs predicted ('-11',)
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs predicted not_stated; `currency` gold ('USD',) vs predicted not_stated; `payment_terms` gold ('wire transfer in advance',) vs predicted ('charged on export',); `gst.treatment` gold not_charged vs predicted not_stated; `line_items[2].description` gold <missing> vs predicted ('tax',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted not_stated; `line_items[2].unit_price` gold <missing> vs predicted not_stated; and 2 more
