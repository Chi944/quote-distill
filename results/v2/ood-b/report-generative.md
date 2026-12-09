# generative student

Documents: 30

| Measure | Result |
|---|---|
| Parsed as JSON | 23/30 (76.7%) |
| Schema-valid | 19/30 (63.3%) |
| Critical fields exact | 179/270 (66.3%) |
| Line items: precision / recall / F1 | 22/59 (37.3%) / 22/71 (31.0%) / 0.338 |
| Document discounts: precision / recall / F1 | 0/3 (0.0%) / 0/6 (0.0%) / 0.000 |
| Invented values (gold not_stated, predicted stated) | 28/202 (13.9%) |
| Omitted values (gold stated, predicted not_stated) | 41 |
| Arithmetic agrees with gold | 9/30 (30.0%) |
| Arithmetic internally consistent | 9/30 (30.0%) |
| Whole document exact | 0/30 (0.0%) |

| Field | Exact |
|---|---|
| supplier | 20/30 (66.7%) |
| quote_number | 18/30 (60.0%) |
| date | 16/30 (53.3%) |
| currency | 22/30 (73.3%) |
| subtotal | 19/30 (63.3%) |
| total | 20/30 (66.7%) |
| validity | 21/30 (70.0%) |
| payment_terms | 5/30 (16.7%) |
| gst.treatment | 21/30 (70.0%) |
| gst.rate | 22/30 (73.3%) |
| gst.amount | 21/30 (70.0%) |
| line.description (by position) | 44/74 (59.5%) |
| line.quantity (by position) | 48/74 (64.9%) |
| line.unit (by position) | 34/74 (45.9%) |
| line.unit_price (by position) | 48/74 (64.9%) |
| line.discount (by position) | 55/74 (74.3%) |
| line.line_total (by position) | 51/74 (68.9%) |

## Failing documents (30/30)

- **oodb-01** (schema-invalid): `supplier` gold ('Brightwave Aircon Services',) vs predicted ('Kelvin (Brightwave Aircon Services)',); `quote_number` gold ('BWA-2212',) vs predicted not_stated; `subtotal` gold ('2875.00',) vs predicted not_stated; `total` gold ('3133.75',) vs predicted not_stated; `validity` gold ('P14D',) vs predicted ('2026-12-31',); `payment_terms` gold ('pay by paynow after installation',) vs predicted not_stated; `line_items[0].description` gold ('Supply & install 2.5hp wall-mounted unit',) vs predicted ('Office units',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; and 21 more
- **oodb-02**: `date` gold ('2026-12-01',) vs predicted ('2026-12-19',); `subtotal` gold ('1034.00',) vs predicted not_stated; `validity` gold not_stated vs predicted ('P7D',); `payment_terms` gold ('30% deposit to confirm, remainder on the event day',) vs predicted not_stated; `line_items[0].description` gold ('Buffet set B (min. 40 pax)',) vs predicted ('Buffet set B',); `line_items[2].quantity` gold ('1',) vs predicted not_stated; `discounts[0].description` gold ('Returning-client rebate 5%',) vs predicted <missing>; `discounts[0].kind` gold percent vs predicted <missing>; and 2 more
- **oodb-03**: `payment_terms` gold ('payment within 30 days of invoice date',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[0].line_total` gold ('1152.00',) vs predicted ('-1152.00',); `line_items[1].unit` gold not_stated vs predicted ('each',)
- **oodb-04**: `payment_terms` gold ('progress payments: 40% on signing, 50% on carpentry delivery, 10% on handover',) vs predicted not_stated; `gst.treatment` gold inclusive vs predicted exclusive; `gst.rate` gold ('9',) vs predicted not_stated; `gst.amount` gold ('456.61',) vs predicted ('9.00',); `line_items[0].quantity` gold ('1',) vs predicted not_stated; `line_items[0].unit_price` gold not_stated vs predicted ('3850.00',); `line_items[0].line_total` gold ('3850.00',) vs predicted ('1680.00',)
- **oodb-05** (schema-invalid): `total` gold ('626.75',) vs predicted not_stated
- **oodb-06**: `payment_terms` gold ('full payment 3 days before the event',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',); `discounts[0].amount` gold ('120.00',) vs predicted ('-120.00',)
- **oodb-07**: `payment_terms` gold ('payment due on completion, by bank transfer',) vs predicted not_stated; `line_items[0].description` gold ('Supply and install 1.8m Colorbond fence',) vs predicted ('Colorbond fence',); `line_items[2].unit_price` gold not_stated vs predicted ('480.00',)
- **oodb-08**: `quote_number` gold ('QTE-889021',) vs predicted ('Quote QTE-889021',); `date` gold ('2026-12-02',) vs predicted not_stated; `payment_terms` gold ('pay by credit card or paypal at checkout',) vs predicted not_stated; `line_items[0].description` gold ('Ergonomic mesh task chair (black)',) vs predicted ('Ergonomic mesh task chair',); `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',)
- **oodb-09**: `supplier` gold ('Gumleaf Arborists Pty Ltd',) vs predicted ('Gumleaf Arborists',); `subtotal` gold ('3030.00',) vs predicted not_stated; `payment_terms` gold ('invoice is payable 7 days from the job date',) vs predicted not_stated; `line_items[0].description` gold ('Crew of two with climbing gear',) vs predicted ('Crowd of two with climbing gear',); `line_items[1].quantity` gold not_stated vs predicted ('720',); `line_items[1].unit` gold not_stated vs predicted ('lot',)
- **oodb-10**: `quote_number` gold ('TQ-55219',) vs predicted ('TT-9012',); `discounts[0].amount` gold ('53.13',) vs predicted ('-53.13',)
- **oodb-11**: `currency` gold ('AUD',) vs predicted not_stated
- **oodb-12**: `date` gold ('2026-11-30',) vs predicted not_stated; `subtotal` gold ('5840.00',) vs predicted not_stated; `payment_terms` gold ('a $500 deposit secures your install date, with the balance due on commissioning',) vs predicted not_stated; `gst.amount` gold ('584.00',) vs predicted ('58.00',); `line_items[0].description` gold ('10kWh home battery modules',) vs predicted ('Battery upgrade quote',); `line_items[0].quantity` gold ('2',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('lot',); `line_items[0].unit_price` gold ('2450.00',) vs predicted not_stated; and 6 more
- **oodb-13**: `payment_terms` gold ('payment on completion of the job',) vs predicted not_stated; `line_items[0].description` gold ('Native hedge planting — griselinia 1.5L',) vs predicted ('Native hedge planting',); `line_items[2].unit_price` gold not_stated vs predicted ('350.00',)
- **oodb-14** (no JSON): `supplier` gold ('Harbourside Canvas Co.',) vs predicted <missing>; `quote_number` gold ('HC-2311',) vs predicted <missing>; `date` gold ('2026-12-02',) vs predicted <missing>; `currency` gold ('NZD',) vs predicted <missing>; `subtotal` gold not_stated vs predicted <missing>; `total` gold ('6780.00',) vs predicted <missing>; `validity` gold ('P21D',) vs predicted <missing>; `payment_terms` gold ('half up front, half on fitting',) vs predicted <missing>; and 9 more
- **oodb-15**: `quote_number` gold ('TU-Q-1288',) vs predicted ('QUOTE TU-Q-1288',); `date` gold ('2026-12-03',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',); `discounts[0].description` gold ('Bulk order discount (10%)',) vs predicted ('Subtotal discount 10%',); `discounts[0].amount` gold ('241.40',) vs predicted ('-241.40',)
- **oodb-16** (no JSON): `supplier` gold ('PUKEKO VET SUPPLIES',) vs predicted <missing>; `quote_number` gold ('PVS-04417',) vs predicted <missing>; `date` gold ('2026-12-01',) vs predicted <missing>; `currency` gold ('NZD',) vs predicted <missing>; `subtotal` gold ('1819.20',) vs predicted <missing>; `total` gold ('2092.08',) vs predicted <missing>; `validity` gold ('P30D',) vs predicted <missing>; `payment_terms` gold ('net 20 days',) vs predicted <missing>; and 21 more
- **oodb-17** (no JSON): `supplier` gold ('Ironsand Builders Ltd',) vs predicted <missing>; `quote_number` gold ('IB-FP-0332',) vs predicted <missing>; `date` gold ('2026-12-04',) vs predicted <missing>; `currency` gold not_stated vs predicted <missing>; `subtotal` gold ('7190.00',) vs predicted <missing>; `total` gold ('8268.50',) vs predicted <missing>; `validity` gold ('2027-01-31',) vs predicted <missing>; `payment_terms` gold ('10% deposit, then each stage invoiced on completion, due within 5 working days',) vs predicted <missing>; and 21 more
- **oodb-18**: `supplier` gold ('Flat White Roasters',) vs predicted ('Aroha, Ltd.',); `payment_terms` gold ('pay by the 20th',) vs predicted ('the 20th',); `gst.treatment` gold inclusive vs predicted exclusive; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',)
- **oodb-19**: `payment_terms` gold ('30 hari / days',) vs predicted ('30 hour',); `line_items[2].quantity` gold ('1',) vs predicted not_stated
- **oodb-20** (no JSON): `supplier` gold ('Medivance Healthcare (M) Sdn. Bhd.',) vs predicted <missing>; `quote_number` gold ('MVH/Q/26/1204',) vs predicted <missing>; `date` gold ('2026-12-03',) vs predicted <missing>; `currency` gold ('MYR',) vs predicted <missing>; `subtotal` gold not_stated vs predicted <missing>; `total` gold ('12512.00',) vs predicted <missing>; `validity` gold ('P60D',) vs predicted <missing>; `payment_terms` gold ('50% with purchase order, 50% within 30 days of delivery',) vs predicted <missing>; and 15 more
- **oodb-21**: `date` gold ('2026-11-30',) vs predicted not_stated; `payment_terms` gold ('deposit rm500 to book the date; balance on the event day',) vs predicted not_stated; `discounts[0].description` gold ('Year-end promo',) vs predicted <missing>; `discounts[0].kind` gold amount vs predicted <missing>; `discounts[0].rate` gold not_stated vs predicted <missing>; `discounts[0].amount` gold ('200.00',) vs predicted <missing>
- **oodb-22**: `total` gold ('2310.00',) vs predicted not_stated; `payment_terms` gold ('bayaran tunai semasa penghantaran (cash upon delivery)',) vs predicted not_stated; `line_items[0].description` gold ('Baju korporat (corporate shirt), embroidered logo',) vs predicted ('Koronat korporat (corporate shirt), embroidered logo',)
- **oodb-23** (no JSON): `supplier` gold ('TEKNO HIDRAULIK SDN BHD',) vs predicted <missing>; `quote_number` gold ('TH-SCP-0451',) vs predicted <missing>; `date` gold ('2026-12-02',) vs predicted <missing>; `currency` gold ('MYR',) vs predicted <missing>; `subtotal` gold not_stated vs predicted <missing>; `total` gold ('11400.00',) vs predicted <missing>; `validity` gold ('2027-01-15',) vs predicted <missing>; `payment_terms` gold ('net 45 days from invoice',) vs predicted <missing>; and 15 more
- **oodb-24**: `date` gold ('2026-12-01',) vs predicted not_stated; `payment_terms` gold ('payment is due 14 days after delivery',) vs predicted not_stated; `line_items[2].unit_price` gold not_stated vs predicted ('180.00',)
- **oodb-25**: `payment_terms` gold ('due upon receipt',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',)
- **oodb-26** (no JSON): `supplier` gold ('Lakeshore Data Consulting LLC',) vs predicted <missing>; `quote_number` gold ('LDC-2026-58',) vs predicted <missing>; `date` gold ('2026-12-02',) vs predicted <missing>; `currency` gold not_stated vs predicted <missing>; `subtotal` gold ('6925.00',) vs predicted <missing>; `total` gold ('6578.75',) vs predicted <missing>; `validity` gold ('2027-01-15',) vs predicted <missing>; `payment_terms` gold ('50% at kickoff, 50% on delivery, net 15',) vs predicted <missing>; and 19 more
- **oodb-27** (schema-invalid): `quote_number` gold ('BPS-3310',) vs predicted ('Quote BPS-3310',); `date` gold ('2026-12-01',) vs predicted not_stated; `payment_terms` gold ('payment required in full before printing',) vs predicted not_stated; `line_items[0].unit` gold not_stated vs predicted ('each',); `line_items[1].unit` gold not_stated vs predicted ('each',); `line_items[2].unit` gold not_stated vs predicted ('amount',)
- **oodb-28** (schema-invalid): `line_items[0].description` gold ('Rooftop unit, 5-ton, gas/electric',) vs predicted ('Rooftop unit, 5-tonne gas/electric',); `line_items[0].discount` gold ('amount', '150.00') vs predicted ('amount', '-150.00')
- **oodb-29** (no JSON): `supplier` gold ('Petal & Stem Floral Design',) vs predicted <missing>; `quote_number` gold ('PS-1207',) vs predicted <missing>; `date` gold ('2026-11-30',) vs predicted <missing>; `currency` gold not_stated vs predicted <missing>; `subtotal` gold not_stated vs predicted <missing>; `total` gold ('2405.00',) vs predicted <missing>; `validity` gold ('P30D',) vs predicted <missing>; `payment_terms` gold ('a 25% non-refundable retainer holds your date, with the remaining balance due two weeks before the wedding',) vs predicted <missing>; and 15 more
- **oodb-30**: `payment_terms` gold ('progress billing monthly; 5% retainage released at substantial completion',) vs predicted not_stated; `line_items[0].description` gold ('Base bid – tear-off and new TPO membrane (lump sum)',) vs predicted ('Tear-off and new TPO membrane',); `line_items[0].unit` gold not_stated vs predicted ('lot',); `line_items[1].description` gold ('Insulation upgrade to R-30 (lump sum)',) vs predicted ('Insulation upgrade to R-30',); `line_items[1].quantity` gold not_stated vs predicted ('3200',); `line_items[1].unit` gold not_stated vs predicted ('l',); `line_items[1].unit_price` gold not_stated vs predicted ('3200.00',); `line_items[2].unit` gold not_stated vs predicted ('l',)
