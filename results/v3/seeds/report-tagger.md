# tagger student

Documents: 5

| Measure | Result |
|---|---|
| Parsed as JSON | 5/5 (100.0%) |
| Schema-valid | 5/5 (100.0%) |
| Critical fields exact | 43/45 (95.6%) |
| Line items: precision / recall / F1 | 13/21 (61.9%) / 13/17 (76.5%) / 0.684 |
| Document discounts: precision / recall / F1 | 0/3 (0.0%) / 0/1 (0.0%) / 0.000 |
| Invented values (gold not_stated, predicted stated) | 2/35 (5.7%) |
| Omitted values (gold stated, predicted not_stated) | 13 |
| Arithmetic agrees with gold | 5/5 (100.0%) |
| Arithmetic internally consistent | 4/5 (80.0%) |
| Whole document exact | 0/5 (0.0%) |

| Field | Exact |
|---|---|
| supplier | 5/5 (100.0%) |
| quote_number | 4/5 (80.0%) |
| date | 5/5 (100.0%) |
| currency | 5/5 (100.0%) |
| subtotal | 5/5 (100.0%) |
| total | 5/5 (100.0%) |
| validity | 5/5 (100.0%) |
| payment_terms | 4/5 (80.0%) |
| gst.treatment | 5/5 (100.0%) |
| gst.rate | 5/5 (100.0%) |
| gst.amount | 4/5 (80.0%) |
| line.description (by position) | 11/21 (52.4%) |
| line.quantity (by position) | 11/21 (52.4%) |
| line.unit (by position) | 12/21 (57.1%) |
| line.unit_price (by position) | 11/21 (52.4%) |
| line.discount (by position) | 17/21 (81.0%) |
| line.line_total (by position) | 11/21 (52.4%) |

## Failing documents (5/5)

- **seed-01**: `quote_number` gold ('KLH-Q-26-0417',) vs predicted ('-0000417-',); `discounts[0].description` gold ('5% project disount',) vs predicted ('Less 5% project disount',)
- **seed-02**: `gst.amount` gold ('584.21',) vs predicted ('0.00',); `line_items[0].unit_price` gold ('285.00',) vs predicted not_stated; `discounts[0].description` gold <missing> vs predicted ('000',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **seed-03**: `payment_terms` gold not_stated vs predicted ('subject to change w/o notice. stock ready, can deliver within 3',); `line_items[0].description` gold ('Galvinised pipe 25mm x 6m',) vs predicted ('fittings',); `line_items[0].quantity` gold ('40',) vs predicted not_stated; `line_items[0].unit` gold ('length',) vs predicted not_stated; `line_items[0].unit_price` gold ('38.50',) vs predicted not_stated; `line_items[0].line_total` gold ('1540.00',) vs predicted not_stated; `line_items[1].description` gold ('Elbow 90deg 25mm (galv)',) vs predicted ('Galvinised pipe 25mm x 6m',); `line_items[1].quantity` gold ('60',) vs predicted ('40',); and 9 more
- **seed-04**: `line_items[4].description` gold ('Freight (DHL Express)',) vs predicted ('Freight',); `line_items[4].quantity` gold ('1',) vs predicted not_stated; `line_items[4].unit_price` gold ('45.00',) vs predicted not_stated; `line_items[4].line_total` gold ('45.00',) vs predicted not_stated; `line_items[5].description` gold <missing> vs predicted ('Express',); `line_items[5].quantity` gold <missing> vs predicted ('1',); `line_items[5].unit` gold <missing> vs predicted not_stated; `line_items[5].unit_price` gold <missing> vs predicted ('45.00',); and 2 more
- **seed-05**: `line_items[0].description` gold ('H3.2 treated pine 90x45 in 4.8m lengths',) vs predicted ('the deck we',); `line_items[0].quantity` gold ('24',) vs predicted not_stated; `line_items[0].unit` gold ('length',) vs predicted not_stated; `line_items[0].unit_price` gold ('11.60',) vs predicted not_stated; `line_items[0].line_total` gold ('278.40',) vs predicted not_stated; `line_items[1].description` gold ('decking screws',) vs predicted ('suggest H3.2 treated pine 90x45 in 4.8m lengths',); `line_items[1].quantity` gold ('3',) vs predicted ('24',); `line_items[1].unit` gold ('box',) vs predicted ('length',); and 22 more
