# tagger student

Documents: 300

| Measure | Result |
|---|---|
| Parsed as JSON | 300/300 (100.0%) |
| Schema-valid | 300/300 (100.0%) |
| Critical fields exact | 2700/2700 (100.0%) |
| Line items: precision / recall / F1 | 1318/1318 (100.0%) / 1318/1318 (100.0%) / 1.000 |
| Document discounts: precision / recall / F1 | 76/119 (63.9%) / 76/77 (98.7%) / 0.776 |
| Invented values (gold not_stated, predicted stated) | 0/2384 (0.0%) |
| Omitted values (gold stated, predicted not_stated) | 1 |
| Arithmetic agrees with gold | 284/300 (94.7%) |
| Arithmetic internally consistent | 259/300 (86.3%) |
| Whole document exact | 264/300 (88.0%) |

| Field | Exact |
|---|---|
| supplier | 300/300 (100.0%) |
| quote_number | 300/300 (100.0%) |
| date | 300/300 (100.0%) |
| currency | 300/300 (100.0%) |
| subtotal | 300/300 (100.0%) |
| total | 300/300 (100.0%) |
| validity | 300/300 (100.0%) |
| payment_terms | 300/300 (100.0%) |
| gst.treatment | 300/300 (100.0%) |
| gst.rate | 300/300 (100.0%) |
| gst.amount | 300/300 (100.0%) |
| line.description (by position) | 1318/1318 (100.0%) |
| line.quantity (by position) | 1318/1318 (100.0%) |
| line.unit (by position) | 1318/1318 (100.0%) |
| line.unit_price (by position) | 1318/1318 (100.0%) |
| line.discount (by position) | 1318/1318 (100.0%) |
| line.line_total (by position) | 1318/1318 (100.0%) |

## Failing documents (36/300)

- **test-candidates-s1-000029**: `discounts[0].description` gold <missing> vs predicted ('.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000160**: `discounts[1].description` gold <missing> vs predicted ('2.5% discount',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('2.5',); `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000163**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000228**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000258**: `discounts[0].rate` gold ('10',) vs predicted not_stated
- **test-candidates-s1-000365**: `discounts[0].description` gold <missing> vs predicted ('2',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000460**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000677**: `discounts[1].description` gold <missing> vs predicted ('2.5% discount',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('2.5',); `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000683**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000751**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000802**: `discounts[0].description` gold <missing> vs predicted ('3',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000845**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000924**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-000958**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001069**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001090**: `discounts[0].description` gold <missing> vs predicted ('3',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001192**: `discounts[1].description` gold <missing> vs predicted ('2.5% discount',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('2.5',); `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001206**: `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001344**: `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001482**: `discounts[0].description` gold <missing> vs predicted ('.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('5',); `discounts[0].amount` gold <missing> vs predicted ('2.00',)
- **test-candidates-s1-001580**: `discounts[1].description` gold <missing> vs predicted ('.5% discount',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('5',); `discounts[1].amount` gold <missing> vs predicted ('2.00',)
- **test-candidates-s1-001660**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001682**: `discounts[0].description` gold <missing> vs predicted ('3',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001822**: `discounts[0].description` gold <missing> vs predicted ('2% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-001928**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002077**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002178**: `discounts[0].description` gold <missing> vs predicted ('2',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002226**: `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002239**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002378**: `discounts[0].description` gold <missing> vs predicted ('2',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002385**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002388**: `discounts[1].description` gold <missing> vs predicted ('2.5% discount',); `discounts[1].kind` gold <missing> vs predicted percent; `discounts[1].rate` gold <missing> vs predicted ('2.5',); `discounts[1].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002517**: `discounts[0].description` gold <missing> vs predicted ('discount',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002693**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002957**: `discounts[0].description` gold <missing> vs predicted ('2.5% discount',); `discounts[0].kind` gold <missing> vs predicted percent; `discounts[0].rate` gold <missing> vs predicted ('2.5',); `discounts[0].amount` gold <missing> vs predicted not_stated
- **test-candidates-s1-002970**: `discounts[0].description` gold <missing> vs predicted ('3',); `discounts[0].kind` gold <missing> vs predicted amount; `discounts[0].rate` gold <missing> vs predicted not_stated; `discounts[0].amount` gold <missing> vs predicted not_stated; `discounts[1].description` gold <missing> vs predicted ('discount',); `discounts[1].kind` gold <missing> vs predicted amount; `discounts[1].rate` gold <missing> vs predicted not_stated; `discounts[1].amount` gold <missing> vs predicted not_stated
