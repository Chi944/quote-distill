import json
from pathlib import Path

from quote_distill.metrics import score_document
from quote_distill.schema import schema_errors
from quote_distill.student.decode import TAGS, decode, parse_date, tag_of
from quote_distill.student.spans import align

ROOT = Path(__file__).resolve().parents[1]


def pilot_records() -> list[dict]:
    return [json.loads(line) for line in open(ROOT / "data" / "pilot" / "pilot-20.jsonl", encoding="utf-8")]


def gold_spans(r: dict) -> list[tuple[int, int, str]]:
    return [(s, e, tag_of(p)) for p, (s, e) in align(r["label"], r["text"]).spans.items()]


def test_gold_spans_decode_to_the_gold_label():
    for r in pilot_records():
        spans = gold_spans(r)
        assert {t for _, _, t in spans} <= set(TAGS)
        pred = decode(r["text"], spans, r["label"]["gst"]["treatment"], r["meta"].get("locale") == "US")
        assert not schema_errors(pred), r["id"]
        assert score_document(r["id"], r["label"], pred).exact, r["id"]


def test_nothing_tagged_is_not_stated_and_still_valid():
    pred = decode("Hello", [], "not_stated")
    assert not schema_errors(pred)
    assert pred["supplier"] == {"state": "not_stated"} and pred["line_items"] == [] and pred["currency"]["state"] == "not_stated"


def test_items_sharing_a_line_group_by_description():
    text = "For Bolts you'd need 3 pcs at RM2.00 each which comes to RM6.00. For Nuts you'd need 4 pcs at RM1.00 each."
    spans = [(text.index(w, start), text.index(w, start) + len(w), t) for w, t, start in [
        ("Bolts", "line_items.description", 0), ("3", "line_items.quantity", 0), ("RM6.00", "line_items.line_total", 0),
        ("Nuts", "line_items.description", 0), ("4", "line_items.quantity", 60)]]
    pred = decode(text, spans, "not_stated")
    assert [li["quantity"]["value"] for li in pred["line_items"]] == ["3", "4"]
    assert pred["line_items"][1]["line_total"] == {"state": "not_stated"}
    assert pred["currency"]["value"] == "MYR"  # read from inside a price


def test_date_order_and_credit_brackets():
    assert parse_date("05/06/2026", month_first=False).isoformat() == "2026-06-05"
    assert parse_date("05/06/2026", month_first=True).isoformat() == "2026-05-06"
    assert parse_date("Prices valid until 30 Oct 2026", month_first=False).isoformat() == "2026-10-30"
    text = "Credit (50.00)"
    pred = decode(text, [(7, 14, "total")], "not_stated")
    assert pred["total"]["value"] == "-50.00"


def test_payment_terms_pieces_on_one_line_are_joined():
    text = "Valid 7 days.\nTerms: Cash or cheque upon delivery.\nNet 30 next line"
    s = text.index("Cash")
    pieces = [(s, s + 7, "payment_terms"), (s + 8, s + 30, "payment_terms"), (s + 20, s + 24, "validity")]
    assert decode(text, pieces, "not_stated")["payment_terms"]["value"] == "cash or cheque upon delivery"
    # A piece on another line is not joined: the first line's stretch is kept.
    other = text.index("Net 30")
    assert decode(text, [(s, s + 7, "payment_terms"), (other, other + 6, "payment_terms")],
                  "not_stated")["payment_terms"]["value"] == "cash or"


def test_quote_number_is_widened_to_the_whole_code():
    text = "Ref BWA-2212\nProposal KRE-P-2026-311.\nNo.Q-77 here"

    def qn(part: str) -> str:
        s = text.index(part)
        return decode(text, [(s, s + len(part), "quote_number")], "not_stated")["quote_number"]["raw"]
    assert qn("2212") == "BWA-2212"
    assert qn("RE-P-2026-") == "KRE-P-2026-311"  # and the sentence's full stop stays out
    assert qn("Q-7") == "Q-77"  # "No." is not part of the code


def test_supplier_loses_a_trailing_separator():
    text = "Boundary Line Fencing — quote\nKaiyo Systems Pte. Ltd."
    pred = decode(text, [(0, 23, "supplier")], "not_stated")
    assert pred["supplier"]["raw"] == "Boundary Line Fencing"
    s = text.index("Kaiyo")
    assert decode(text, [(s, len(text), "supplier")], "not_stated")["supplier"]["raw"] == "Kaiyo Systems Pte. Ltd."


def test_edge_rules_change_no_gold_span_in_the_test_set():
    import json
    from pathlib import Path

    from quote_distill.student.decode import _edges
    root = Path(__file__).resolve().parents[1]
    for line in (root / "data" / "test" / "docs.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        for field in ("quote_number", "supplier"):
            raw = r["label"][field].get("raw")
            if raw and (i := r["text"].find(raw)) >= 0:
                assert _edges(r["text"], i, i + len(raw), field) == (i, i + len(raw)), (r["id"], raw)
