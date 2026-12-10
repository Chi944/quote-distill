# tagger student

Documents: 30

| Measure | Result |
|---|---|
| Parsed as JSON | 30/30 (100.0%) |
| Schema-valid | 29/30 (96.7%) |
| Critical fields exact | 218/270 (80.7%) |
| Line items: precision / recall / F1 | 47/91 (51.6%) / 47/71 (66.2%) / 0.580 |
| Document discounts: precision / recall / F1 | 0/12 (0.0%) / 0/6 (0.0%) / 0.000 |
| Invented values (gold not_stated, predicted stated) | 11/202 (5.4%) |
| Omitted values (gold stated, predicted not_stated) | 88 |
| Arithmetic agrees with gold | 21/30 (70.0%) |
| Arithmetic internally consistent | 21/30 (70.0%) |
| Whole document exact | 2/30 (6.7%) |

| Field | Exact |
|---|---|
| supplier | 26/30 (86.7%) |
| quote_number | 18/30 (60.0%) |
| date | 27/30 (90.0%) |
| currency | 23/30 (76.7%) |
| subtotal | 24/30 (80.0%) |
| total | 19/30 (63.3%) |
| validity | 23/30 (76.7%) |
| payment_terms | 20/30 (66.7%) |
| gst.treatment | 25/30 (83.3%) |
| gst.rate | 29/30 (96.7%) |
| gst.amount | 27/30 (90.0%) |
| line.description (by position) | 43/91 (47.3%) |
| line.quantity (by position) | 54/91 (59.3%) |
| line.unit (by position) | 55/91 (60.4%) |
| line.unit_price (by position) | 49/91 (53.8%) |
| line.discount (by position) | 69/91 (75.8%) |
| line.line_total (by position) | 45/91 (49.5%) |

## Failing documents (28/30)

- **oodb-01**: `supplier` gold ('Brightwave Aircon Services',) vs predicted not_stated; `date` gold ('2026-12-02',) vs predicted not_stated; `subtotal` gold ('2875.00',) vs predicted not_stated; `total` gold ('3133.75',) vs predicted not_stated; `validity` gold ('P14D',) vs predicted not_stated; `payment_terms` gold ('pay by paynow after installation',) vs predicted ('pay by paynow after installation ok',); `gst.amount` gold ('258.75',) vs predicted ('2.00',); `line_items[0].description` gold ('Supply & install 2.5hp wall-mounted unit',) vs predicted ('Hi boss, quotation for the office units',); and 26 more
- **oodb-02**: `date` gold ('2026-12-01',) vs predicted ('2026-12-19',); `subtotal` gold ('1034.00',) vs predicted not_stated; `payment_terms` gold ('30% deposit to confirm, remainder on the event day',) vs predicted ('days before the event. 30% deposit to confirm, remainder on the event day',); `gst.rate` gold ('9',) vs predicted not_stated; `line_items[0].description` gold ('Buffet set B (min. 40 pax)',) vs predicted ('Buffet set B',); `line_items[0].quantity` gold ('40',) vs predicted not_stated; `line_items[0].unit` gold ('each',) vs predicted not_stated; `line_items[0].unit_price` gold ('18.90',) vs predicted not_stated; and 36 more
- **oodb-03**: `currency` gold ('SGD',) vs predicted not_stated; `validity` gold ('P30D',) vs predicted not_stated; `payment_terms` gold ('payment within 30 days of invoice date',) vs predicted ('lead time 2 weeks. quotation valid 30 days. payment within 30 days of invoice date. prices exclude onsite configuration',)
- **oodb-04**: `payment_terms` gold ('progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover',) vs predicted ('40% on signing, 50% on carpentry delivery, 10% on handover',); `gst.treatment` gold inclusive vs predicted exclusive; `line_items[0].description` gold ('Kitchen cabinet package (top and bottom, quartz top)',) vs predicted ('Kitchen cabinet package',); `line_items[0].quantity` gold ('1',) vs predicted not_stated; `line_items[0].unit` gold ('set',) vs predicted not_stated; `line_items[0].line_total` gold ('3850.00',) vs predicted not_stated; `line_items[1].description` gold ('Feature wall panelling',) vs predicted ('top and bottom, quartz top)',); `line_items[1].quantity` gold ('8',) vs predicted ('1',); and 13 more
- **oodb-05**: `currency` gold ('SGD',) vs predicted not_stated; `total` gold ('626.75',) vs predicted ('75.00',); `payment_terms` gold not_stated vs predicted ('will be emailed for approval',); `line_items[1].unit` gold ('box',) vs predicted not_stated; `line_items[2].line_total` gold ('95.00',) vs predicted not_stated; `line_items[3].description` gold <missing> vs predicted (')',); `line_items[3].quantity` gold <missing> vs predicted not_stated; `line_items[3].unit` gold <missing> vs predicted not_stated; and 3 more
- **oodb-06**: `supplier` gold ('STAGEPOINT EVENTS PTE LTD',) vs predicted ('STAGEPOINT EVENTS PTE LTD —',); `discounts[0].amount` gold ('120.00',) vs predicted ('-120.00',)
- **oodb-08**: `supplier` gold ('Southern Cross Office Supply',) vs predicted not_stated; `quote_number` gold ('QTE-889021',) vs predicted ('TE-889021',); `subtotal` gold not_stated vs predicted ('8028.00',); `total` gold ('8028.00',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `line_items[0].description` gold ('Ergonomic mesh task chair (black)',) vs predicted ('Ergonomic mesh task chair',); `line_items[0].quantity` gold ('6',) vs predicted not_stated; `line_items[0].unit_price` gold ('1249.00',) vs predicted not_stated; and 14 more
- **oodb-09**: `total` gold ('3333.00',) vs predicted not_stated; `line_items[0].description` gold ('Crew of two with climbing gear',) vs predicted ('backyard',); `line_items[0].quantity` gold ('14',) vs predicted not_stated; `line_items[0].unit` gold ('hour',) vs predicted not_stated; `line_items[0].unit_price` gold ('165.00',) vs predicted not_stated; `line_items[0].line_total` gold ('2310.00',) vs predicted not_stated; `line_items[1].description` gold ('Stump grinding and green waste removal',) vs predicted ('Crew of two with climbing gear',); `line_items[1].quantity` gold not_stated vs predicted ('14',); and 9 more
- **oodb-10**: `quote_number` gold ('TQ-55219',) vs predicted not_stated; `subtotal` gold ('1771.00',) vs predicted not_stated; `total` gold ('1889.66',) vs predicted ('1.00',); `line_items[0].description` gold ('90x45 MGP10 pine, 2.4m',) vs predicted ('x45 MGP10 pine, 2.4m',); `discounts[0].description` gold ('Trade discount 3%',) vs predicted ('90',); `discounts[0].kind` gold percent vs predicted amount; `discounts[0].rate` gold ('3',) vs predicted not_stated; `discounts[0].amount` gold ('53.13',) vs predicted not_stated; and 4 more
- **oodb-11**: `quote_number` gold ('KRE-P-2026-311',) vs predicted ('RE-P-2026-311',); `currency` gold ('AUD',) vs predicted not_stated
- **oodb-12**: `quote_number` gold ('BE-Q-0876',) vs predicted not_stated; `total` gold ('6424.00',) vs predicted not_stated; `payment_terms` gold ('a $500 deposit secures your install date, with the balance due on commissioning',) vs predicted ('be eligible for a state battery rebate',); `gst.treatment` gold exclusive vs predicted not_charged; `gst.amount` gold ('584.00',) vs predicted ('0.00',); `line_items[0].description` gold ('10kWh home battery modules',) vs predicted ('Battery upgrade quote',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit_price` gold ('2450.00',) vs predicted not_stated; and 12 more
- **oodb-14**: `quote_number` gold ('HC-2311',) vs predicted not_stated; `currency` gold ('NZD',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `line_items[0].description` gold ('custom boat covers (UV-stabilised acrylic)',) vs predicted ('make and fit custom boat covers',); `line_items[0].quantity` gold ('4',) vs predicted not_stated; `line_items[0].unit` gold ('set',) vs predicted not_stated; `line_items[0].unit_price` gold ('1695.00',) vs predicted not_stated; `line_items[1].description` gold <missing> vs predicted ('-stabilised acrylic',); and 5 more
- **oodb-15**: `quote_number` gold ('TU-Q-1288',) vs predicted ('-12',); `currency` gold ('NZD',) vs predicted not_stated; `line_items[2].description` gold <missing> vs predicted ('order',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted not_stated; `line_items[2].unit_price` gold <missing> vs predicted not_stated; `line_items[2].discount` gold <missing> vs predicted not_stated; `line_items[2].line_total` gold <missing> vs predicted not_stated; and 12 more
- **oodb-16**: `quote_number` gold ('PVS-04417',) vs predicted ('-04417',); `currency` gold ('NZD',) vs predicted not_stated; `subtotal` gold ('1819.20',) vs predicted not_stated; `total` gold ('2092.08',) vs predicted ('1819.20',); `gst.amount` gold ('272.88',) vs predicted not_stated; `line_items[2].unit_price` gold not_stated vs predicted ('272.88',)
- **oodb-17**: `subtotal` gold ('7190.00',) vs predicted not_stated; `total` gold ('8268.50',) vs predicted ('268.00',); `validity` gold ('2027-01-31',) vs predicted not_stated; `line_items[0].description` gold ('Stage 1 – Deck framing and decking (lump sum)',) vs predicted ('De',); `line_items[0].line_total` gold ('5400.00',) vs predicted not_stated; `line_items[1].description` gold ('Stage 2 – Pergola with polycarbonate roof (lump sum)',) vs predicted ('and per',); `line_items[1].line_total` gold ('1250.00',) vs predicted not_stated; `line_items[2].description` gold ('Balustrade glass panels',) vs predicted ('ola',); and 21 more
- **oodb-18**: `payment_terms` gold ('pay by the 20th',) vs predicted ('usual account, pay by the 20th',); `gst.treatment` gold inclusive vs predicted exclusive
- **oodb-19**: `validity` gold ('2026-12-31',) vs predicted not_stated
- **oodb-20**: `quote_number` gold ('MVH/Q/26/1204',) vs predicted ('Q/26/1204',); `validity` gold ('P60D',) vs predicted not_stated; `payment_terms` gold ('50% with purchase order, 50% within 30 days of delivery',) vs predicted ('3-4 weeks',)
- **oodb-21**: `line_items[2].description` gold <missing> vs predicted ('Year-end promo',); `line_items[2].quantity` gold <missing> vs predicted not_stated; `line_items[2].unit` gold <missing> vs predicted not_stated; `line_items[2].unit_price` gold <missing> vs predicted not_stated; `line_items[2].discount` gold <missing> vs predicted not_stated; `line_items[2].line_total` gold <missing> vs predicted not_stated; `discounts[0].description` gold ('Year-end promo',) vs predicted <missing>; `discounts[0].kind` gold amount vs predicted <missing>; and 2 more
- **oodb-22**: `payment_terms` gold ('bayaran tunai semasa penghantaran (cash upon delivery)',) vs predicted ('bayaran tunai semasa penghantaran (cash upon delivery',)
- **oodb-23**: `quote_number` gold ('TH-SCP-0451',) vs predicted ('TH-SCP-045',); `line_items[0].description` gold ('Annual overhaul of hydraulic press line (lump sum)',) vs predicted ('Annual overhaul of hydraulic press line',); `line_items[0].unit` gold not_stated vs predicted ('lot',)
- **oodb-24**: `quote_number` gold ('PS-7719',) vs predicted not_stated
- **oodb-25**: `quote_number` gold ('CP-SQ-20461',) vs predicted ('20',); `currency` gold ('USD',) vs predicted not_stated; `total` gold ('4776.00',) vs predicted ('12.00',); `validity` gold ('2026-12-31',) vs predicted not_stated
- **oodb-26**: `total` gold ('6578.75',) vs predicted ('6578.00',); `discounts[0].description` gold ('Nonprofit discount (5%)',) vs predicted ('Nonprofit discount',); `discounts[0].kind` gold percent vs predicted amount; `discounts[0].rate` gold ('5',) vs predicted not_stated; `discounts[0].amount` gold ('346.25',) vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('5%',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('5',); and 1 more
- **oodb-27**: `quote_number` gold ('BPS-3310',) vs predicted not_stated; `line_items[0].description` gold ('Flyers, 8.5x11 gloss, 4/4',) vs predicted ('Flyers, 8.5x11 gloss',); `line_items[0].quantity` gold ('250',) vs predicted not_stated; `line_items[0].unit_price` gold ('1.89',) vs predicted not_stated; `line_items[0].line_total` gold ('472.50',) vs predicted not_stated; `line_items[1].description` gold ('Envelopes, #10 printed',) vs predicted ('4/4',); `line_items[1].unit_price` gold ('0.62',) vs predicted ('1.89',); `line_items[1].line_total` gold ('155.00',) vs predicted ('472.50',); and 10 more
- **oodb-28** (schema-invalid): `line_items[0].discount` gold ('amount', '150.00') vs predicted ('amount', '-150.00')
- **oodb-29**: `supplier` gold ('Petal & Stem Floral Design',) vs predicted ('Pet',); `date` gold ('2026-11-30',) vs predicted not_stated; `total` gold ('2405.00',) vs predicted not_stated; `validity` gold ('P30D',) vs predicted not_stated; `line_items[0].description` gold ('centerpieces',) vs predicted ('create',); `line_items[0].unit_price` gold ('87.50',) vs predicted not_stated; `line_items[0].line_total` gold ('1575.00',) vs predicted not_stated; `line_items[1].description` gold ('arch installations',) vs predicted ('centerpieces',); and 9 more
- **oodb-30**: `payment_terms` gold ('progress billing monthly; 5% retainage released at substantial completion',) vs predicted ('separately',); `line_items[0].description` gold ('Base bid – tear-off and new TPO membrane (lump sum)',) vs predicted ('-',); `line_items[0].line_total` gold ('12500.00',) vs predicted not_stated; `line_items[1].description` gold ('Insulation upgrade to R-30 (lump sum)',) vs predicted ('Base bid – tear-off and new TPO membrane',); `line_items[1].unit` gold not_stated vs predicted ('lot',); `line_items[1].line_total` gold ('3200.00',) vs predicted ('12500.00',); `line_items[2].description` gold ('Sheet metal coping',) vs predicted ('Insulation upgrade to R-30',); `line_items[2].quantity` gold ('40',) vs predicted not_stated; and 15 more
