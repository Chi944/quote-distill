# tagger student

Documents: 5

| Measure | Result |
|---|---|
| Parsed as JSON | 5/5 (100.0%) |
| Schema-valid | 5/5 (100.0%) |
| Critical fields exact | 43/45 (95.6%) |
| Line items: precision / recall / F1 | 15/22 (68.2%) / 15/17 (88.2%) / 0.769 |
| Document discounts: precision / recall / F1 | 0/2 (0.0%) / 0/1 (0.0%) / 0.000 |
| Invented values (gold not_stated, predicted stated) | 2/35 (5.7%) |
| Omitted values (gold stated, predicted not_stated) | 15 |
| Arithmetic agrees with gold | 4/5 (80.0%) |
| Arithmetic internally consistent | 3/5 (60.0%) |
| Whole document exact | 1/5 (20.0%) |

| Field | Exact |
|---|---|
| supplier | 5/5 (100.0%) |
| quote_number | 4/5 (80.0%) |
| date | 5/5 (100.0%) |
| currency | 5/5 (100.0%) |
| subtotal | 4/5 (80.0%) |
| total | 5/5 (100.0%) |
| validity | 4/5 (80.0%) |
| payment_terms | 3/5 (60.0%) |
| gst.treatment | 5/5 (100.0%) |
| gst.rate | 5/5 (100.0%) |
| gst.amount | 5/5 (100.0%) |
| line.description (by position) | 11/22 (50.0%) |
| line.quantity (by position) | 11/22 (50.0%) |
| line.unit (by position) | 12/22 (54.5%) |
| line.unit_price (by position) | 12/22 (54.5%) |
| line.discount (by position) | 17/22 (77.3%) |
| line.line_total (by position) | 11/22 (50.0%) |

## Failing documents (4/5)

- **seed-01**: `quote_number` gold ('KLH-Q-26-0417',) vs predicted ('M9-0000417-X',); `validity` gold ('P14D',) vs predicted not_stated; `line_items[3].description` gold <missing> vs predicted ('project dis',); `line_items[3].quantity` gold <missing> vs predicted not_stated; `line_items[3].unit` gold <missing> vs predicted not_stated; `line_items[3].unit_price` gold <missing> vs predicted not_stated; `line_items[3].discount` gold <missing> vs predicted not_stated; `line_items[3].line_total` gold <missing> vs predicted not_stated; and 6 more
- **seed-03**: `payment_terms` gold not_stated vs predicted ('subject to change w/o notice. stock ready, can deliver within 3',); `line_items[0].description` gold ('Galvinised pipe 25mm x 6m',) vs predicted ('fittings',); `line_items[0].quantity` gold ('40',) vs predicted not_stated; `line_items[0].unit` gold ('length',) vs predicted not_stated; `line_items[0].unit_price` gold ('38.50',) vs predicted not_stated; `line_items[0].line_total` gold ('1540.00',) vs predicted not_stated; `line_items[1].description` gold ('Elbow 90deg 25mm (galv)',) vs predicted ('Galvinised pipe 25mm x 6m',); `line_items[1].quantity` gold ('60',) vs predicted ('40',); and 9 more
- **seed-04**: `line_items[4].description` gold ('Freight (DHL Express)',) vs predicted ('Freight (',); `line_items[4].quantity` gold ('1',) vs predicted not_stated; `line_items[4].unit_price` gold ('45.00',) vs predicted not_stated; `line_items[4].line_total` gold ('45.00',) vs predicted not_stated; `line_items[5].description` gold <missing> vs predicted ('HL Express)',); `line_items[5].quantity` gold <missing> vs predicted ('1',); `line_items[5].unit` gold <missing> vs predicted not_stated; `line_items[5].unit_price` gold <missing> vs predicted ('45.00',); and 2 more
- **seed-05**: `subtotal` gold ('388.10',) vs predicted not_stated; `payment_terms` gold ('the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',) vs predicted ('account terms are the 20th of the month following, and you can take 2.5% off if paid within 7 days of invoice',); `line_items[0].description` gold ('H3.2 treated pine 90x45 in 4.8m lengths',) vs predicted ('the deck',); `line_items[0].quantity` gold ('24',) vs predicted not_stated; `line_items[0].unit` gold ('length',) vs predicted not_stated; `line_items[0].unit_price` gold ('11.60',) vs predicted not_stated; `line_items[0].line_total` gold ('278.40',) vs predicted not_stated; `line_items[1].description` gold ('decking screws',) vs predicted ('H3.2 treated pine 90x45 in 4.8m lengths',); and 20 more
