# tagger student

Documents: 30

| Measure | Result |
|---|---|
| Parsed as JSON | 30/30 (100.0%) |
| Schema-valid | 29/30 (96.7%) |
| Critical fields exact | 213/270 (78.9%) |
| Line items: precision / recall / F1 | 56/94 (59.6%) / 56/75 (74.7%) / 0.663 |
| Document discounts: precision / recall / F1 | 2/11 (18.2%) / 2/6 (33.3%) / 0.235 |
| Invented values (gold not_stated, predicted stated) | 2/156 (1.3%) |
| Omitted values (gold stated, predicted not_stated) | 88 |
| Arithmetic agrees with gold | 22/30 (73.3%) |
| Arithmetic internally consistent | 22/30 (73.3%) |
| Whole document exact | 1/30 (3.3%) |

| Field | Exact |
|---|---|
| supplier | 26/30 (86.7%) |
| quote_number | 17/30 (56.7%) |
| date | 24/30 (80.0%) |
| currency | 18/30 (60.0%) |
| subtotal | 23/30 (76.7%) |
| total | 24/30 (80.0%) |
| validity | 23/30 (76.7%) |
| payment_terms | 22/30 (73.3%) |
| gst.treatment | 25/30 (83.3%) |
| gst.rate | 27/30 (90.0%) |
| gst.amount | 29/30 (96.7%) |
| line.description (by position) | 55/94 (58.5%) |
| line.quantity (by position) | 53/94 (56.4%) |
| line.unit (by position) | 64/94 (68.1%) |
| line.unit_price (by position) | 55/94 (58.5%) |
| line.discount (by position) | 76/94 (80.9%) |
| line.line_total (by position) | 51/94 (54.3%) |

## Failing documents (29/30)

- **ood-01**: `quote_number` gold ('NVT/AV/2611-07',) vs predicted ('/2611-07',); `line_items[0].description` gold ('65-inch interactive display',) vs predicted ('of the 65-inch interactive display',); `line_items[1].quantity` gold ('1',) vs predicted not_stated; `line_items[1].unit` gold ('lot',) vs predicted not_stated; `line_items[1].unit_price` gold ('86.00',) vs predicted not_stated; `line_items[2].description` gold <missing> vs predicted ('1',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted ('lot',); and 7 more
- **ood-02**: `gst.treatment` gold exclusive vs predicted not_stated
- **ood-03**: `quote_number` gold ('MCS-Q-0918',) vs predicted ('-Q-0918',); `validity` gold ('P14D',) vs predicted not_stated; `payment_terms` gold ('payment within 7 days of delivery',) vs predicted ('14 days. payment within 7 days of delivery',)
- **ood-04**: `subtotal` gold ('3260.00',) vs predicted not_stated; `line_items[0].line_total` gold ('2500.00',) vs predicted not_stated
- **ood-05**: `supplier` gold ('Greenhook Garden Centre',) vs predicted ('Garden Centre',); `payment_terms` gold ('cash on delivery',) vs predicted ('. payment cash on delivery',); `line_items[1].description` gold ('seedling tray',) vs predicted ('x seedling tray',)
- **ood-06**: `supplier` gold ('Quartzline Scientific Pte Ltd',) vs predicted ('zline Scientific Pte Ltd',); `line_items[0].line_total` gold ('2980.00',) vs predicted not_stated; `discounts[0].amount` gold ('200.00',) vs predicted ('-200.00',)
- **ood-07**: `quote_number` gold ('SEH-4471',) vs predicted ('SE',); `currency` gold ('AUD',) vs predicted not_stated; `subtotal` gold ('1739.00',) vs predicted not_stated; `total` gold ('1912.90',) vs predicted ('1739.00',); `line_items[0].description` gold ('Supply and erect 6x12 m marquee',) vs predicted ('Mar',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit` gold ('day',) vs predicted not_stated; `line_items[0].unit_price` gold ('645.00',) vs predicted not_stated; and 23 more
- **ood-08**: `quote_number` gold ('Q-26-889',) vs predicted ('-',); `currency` gold ('AUD',) vs predicted not_stated
- **ood-09**: `supplier` gold ('Wombat Ridge Solar Pty Ltd',) vs predicted ('W',); `validity` gold ('P45D',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `gst.rate` gold ('10',) vs predicted not_stated
- **ood-10**: `date` gold ('2026-11-03',) vs predicted not_stated; `currency` gold ('AUD',) vs predicted not_stated; `total` gold ('1070.08',) vs predicted not_stated; `validity` gold ('P60D',) vs predicted not_stated; `gst.rate` gold ('10',) vs predicted ('5',); `line_items[0].quantity` gold ('40',) vs predicted ('0',); `line_items[0].line_total` gold ('496.00',) vs predicted not_stated; `line_items[1].quantity` gold ('40',) vs predicted ('0',); and 11 more
- **ood-11**: `supplier` gold ('BLUEWREN MARINE ELECTRONICS PTY LTD',) vs predicted ('BLUEWREN MARINE ELECTRONICS PTY LTD —',); `gst.treatment` gold not_charged vs predicted exclusive
- **ood-12**: `currency` gold ('AUD',) vs predicted not_stated; `subtotal` gold ('519.00',) vs predicted not_stated; `total` gold ('570.90',) vs predicted ('519.00',); `line_items[0].quantity` gold ('5',) vs predicted not_stated; `line_items[0].unit` gold ('box',) vs predicted not_stated; `line_items[0].unit_price` gold ('74.90',) vs predicted not_stated; `line_items[0].line_total` gold ('374.50',) vs predicted not_stated; `line_items[1].description` gold ('Microfibre cloths',) vs predicted ('5',); and 26 more
- **ood-13**: `subtotal` gold ('2639.00',) vs predicted not_stated; `gst.amount` gold ('395.85',) vs predicted ('2639.00',)
- **ood-14**: `quote_number` gold ('KK-3020',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive
- **ood-15** (schema-invalid): `quote_number` gold ('TTS-6602',) vs predicted ('-6602',); `currency` gold ('NZD',) vs predicted not_stated; `total` gold ('1473.84',) vs predicted not_stated; `payment_terms` gold ('booking confirmed on payment',) vs predicted ('booking confirmed on payment;',); `gst.rate` gold ('15',) vs predicted not_stated; `line_items[1].description` gold ('Fire warden refresher',) vs predicted ('site',); `line_items[1].quantity` gold ('8',) vs predicted not_stated; `line_items[1].unit_price` gold ('36.00',) vs predicted not_stated; and 14 more
- **ood-16**: `currency` gold ('NZD',) vs predicted not_stated; `subtotal` gold ('528.00',) vs predicted not_stated; `total` gold ('607.20',) vs predicted ('528.00',); `line_items[0].description` gold ('Seedlings, flax (Phormium), 1 L pots',) vs predicted ('Seedlings, flax',); `line_items[0].quantity` gold ('120',) vs predicted not_stated; `line_items[0].unit` gold ('each',) vs predicted not_stated; `line_items[0].unit_price` gold ('2.35',) vs predicted not_stated; `line_items[0].line_total` gold ('282.00',) vs predicted not_stated; and 17 more
- **ood-17**: `date` gold ('2026-11-06',) vs predicted not_stated; `line_items[0].description` gold ('Shopfront lightbox 2400 x 600',) vs predicted ('Sign',); `line_items[0].quantity` gold ('1',) vs predicted not_stated; `line_items[0].unit_price` gold ('860.00',) vs predicted not_stated; `line_items[0].line_total` gold ('860.00',) vs predicted not_stated; `line_items[1].description` gold ('Vinyl window graphics',) vs predicted ('Shopfront lightbox 2400 x 600',); `line_items[1].quantity` gold ('3',) vs predicted ('1',); `line_items[1].unit_price` gold ('215.00',) vs predicted ('860.00',); and 11 more
- **ood-18**: `quote_number` gold ('RVA-0087',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated
- **ood-19**: `validity` gold ('2026-12-05',) vs predicted not_stated; `line_items[3].description` gold <missing> vs predicted ('hing',); `line_items[3].quantity` gold <missing> vs predicted not_stated; `line_items[3].unit` gold <missing> vs predicted not_stated; `line_items[3].unit_price` gold <missing> vs predicted not_stated; `line_items[3].discount` gold <missing> vs predicted not_stated; `line_items[3].line_total` gold <missing> vs predicted not_stated
- **ood-20**: `quote_number` gold ('KIP/Q/2026/0778',) vs predicted ('Q/2026/0778',); `subtotal` gold ('4260.00',) vs predicted ('0.00',); `total` gold ('4110.00',) vs predicted ('4260.00',); `validity` gold ('P30D',) vs predicted not_stated; `payment_terms` gold ('30% with po, 70% before delivery',) vs predicted ('4-6 weeks. validity 30 days. payment: 30% with po, 70% before delivery',); `line_items[2].description` gold <missing> vs predicted ('Del',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted not_stated; and 9 more
- **ood-21**: `currency` gold ('MYR',) vs predicted not_stated
- **ood-22**: `date` gold ('2026-11-02',) vs predicted ('2026-02-11',)
- **ood-24**: `quote_number` gold ('RSR/26/115',) vs predicted ('26/',); `date` gold ('2026-11-10',) vs predicted not_stated; `currency` gold ('MYR',) vs predicted not_stated; `validity` gold ('P10D',) vs predicted not_stated; `payment_terms` gold ('payment in advance',) vs predicted ('ental period 4 weeks; quote valid 10 days. payment in advance',); `line_items[0].description` gold ('Frame scaffold set (rental)',) vs predicted ('Frame scaffold set',); `line_items[0].quantity` gold ('3',) vs predicted not_stated; `line_items[0].unit` gold ('set',) vs predicted not_stated; and 18 more
- **ood-25**: `line_items[0].description` gold ('27" monitor, USB-C',) vs predicted ('27',); `line_items[0].quantity` gold ('4',) vs predicted not_stated; `line_items[0].unit_price` gold ('349.99',) vs predicted not_stated; `line_items[0].line_total` gold ('1399.96',) vs predicted not_stated; `line_items[1].description` gold ('Monitor arm, single',) vs predicted ('monitor, USB-C',); `line_items[1].unit_price` gold ('79.99',) vs predicted ('349.99',); `line_items[1].line_total` gold ('319.96',) vs predicted ('1399.96',); `line_items[2].description` gold ('Setup service',) vs predicted ('Monitor arm, single',); and 13 more
- **ood-26**: `quote_number` gold ('PLF-77-2091',) vs predicted ('F-77-2091',); `payment_terms` gold ('net 30',) vs predicted ('30',); `line_items[0].quantity` gold ('200',) vs predicted not_stated; `line_items[1].description` gold ('Wood screw #8 x 1-1/4, box of 100',) vs predicted ('Wood screw #',); `line_items[1].quantity` gold ('50',) vs predicted ('8',); `line_items[1].unit_price` gold ('3.15',) vs predicted not_stated; `line_items[1].line_total` gold ('157.50',) vs predicted not_stated; `line_items[2].description` gold ('Freight, LTL',) vs predicted ('x 1-1/4, box of 100',); and 10 more
- **ood-27**: `currency` gold ('USD',) vs predicted not_stated; `subtotal` gold ('6420.00',) vs predicted ('420.00',); `validity` gold ('P45D',) vs predicted not_stated; `payment_terms` gold ('progress billing, net 15',) vs predicted ('bid may be withdrawn if not accepted within 45 days. payment: progress billing, net 15',); `line_items[2].description` gold <missing> vs predicted ('Base',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted not_stated; `line_items[2].unit_price` gold <missing> vs predicted not_stated; and 10 more
- **ood-28**: `quote_number` gold ('CHM-Q-56012',) vs predicted ('M-Q-56012',); `date` gold ('2026-11-10',) vs predicted not_stated
- **ood-29**: `quote_number` gold ('Q-2026-1187',) vs predicted ('26-1187',); `date` gold ('2026-11-06',) vs predicted not_stated; `currency` gold ('USD',) vs predicted not_stated
- **ood-30**: `quote_number` gold ('RSF-EXP-0442',) vs predicted not_stated; `payment_terms` gold ('wire transfer in advance',) vs predicted ('tax not charged on export',); `gst.treatment` gold not_charged vs predicted not_stated; `discounts[0].description` gold <missing> vs predicted ('Sales',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
