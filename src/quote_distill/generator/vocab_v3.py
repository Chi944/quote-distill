"""Generator v3: generator v2 plus wider payment terms and how they are printed (docs/generator-v3.md).

v1 and v2 print payment terms one way: a line of their own, "Payment terms: <a term from a fixed list>." Real
quotations also write them as sentences ("Payment is due 14 days after delivery"), under other labels ("Terms:",
"Billing:"), and on the same line as the validity. v3 composes the terms from parts instead of a fixed list, and
picks one of those printings. Everything else is v2's.

The parts are written from general variation axes (how long, counted from when, deposit and balance, how paid),
not copied from the hand-written check sets; docs/generator-v3.md reports how many of their payment terms happen to
come out of this composer word for word.
"""

import random

# Methods of payment by locale; "any" applies everywhere.
METHODS = {
    "any": ["bank transfer", "EFT", "cheque", "credit card", "cash", "direct deposit"],
    "SG": ["PayNow", "GIRO"],
    "MY": ["DuitNow", "online banking"],
    "AU": ["BPAY", "direct debit"],
    "NZ": ["direct credit", "internet banking"],
    "US": ["ACH", "wire transfer", "check"],
}
DAYS = [7, 10, 14, 15, 20, 21, 28, 30, 45, 60]
FROM = ["from invoice", "from invoice date", "from date of invoice", "after delivery", "after completion",
        "from statement", "of invoice", "of delivery"]
WHEN = ["on completion", "on delivery", "before delivery", "before dispatch", "on installation", "on handover",
        "on collection", "in advance", "on order", "with order", "upon delivery", "on acceptance"]
ORDINALS = ["7th", "15th", "20th", "25th", "last day"]
DEPOSITS = ["10", "20", "25", "30", "40", "50"]


def _days(rng: random.Random) -> str:
    n = rng.choice(DAYS)
    return rng.choice([f"{n} days", f"net {n}", f"Net {n}", f"{n} days {rng.choice(FROM)}", f"net {n} days",
                       f"{n} days end of month", f"EOM + {n}", f"strictly {n} days"])


def _method(rng: random.Random, locale: str) -> str:
    return rng.choice(METHODS["any"] + METHODS.get(locale, []))


def term_value(rng: random.Random, locale: str) -> str:
    """A payment term as it follows a label ("Terms: <this>")."""
    kind = rng.random()
    if kind < 0.3:
        out = _days(rng)
    elif kind < 0.5:
        p = rng.choice(DEPOSITS)
        out = rng.choice([f"{p}% deposit, balance {rng.choice(WHEN)}",
                          f"{p}% {rng.choice(['upfront', 'on order', 'with order', 'on acceptance'])}, "
                          f"{100 - int(p)}% {rng.choice(WHEN)}",
                          f"deposit {p}%, balance {rng.choice(WHEN + [_days(rng)])}"])
    elif kind < 0.7:
        out = f"{_method(rng, locale)} {rng.choice(WHEN + ['within ' + str(rng.choice(DAYS)) + ' days'])}"
    elif kind < 0.82:
        out = rng.choice([f"{rng.choice(ORDINALS)} of the month following invoice",
                          f"{rng.choice(ORDINALS)} of the following month", f"by the {rng.choice(ORDINALS)} of the month"])
    else:
        out = rng.choice(["due on receipt", "due upon receipt", "payable in advance", "full payment in advance",
                          "monthly in advance", "progress claims monthly", "cash on delivery", "COD",
                          "pro forma, payment before dispatch", "account customers only"])
    if rng.random() < 0.12:
        out += f", net {rng.choice(DAYS)}"
    return out[0].upper() + out[1:] if rng.random() < 0.6 else out


def term_sentence(rng: random.Random, locale: str) -> str:
    """A payment term written as a sentence with no label; the whole sentence is the term."""
    n, p = rng.choice(DAYS), rng.choice(DEPOSITS)
    return rng.choice([
        f"Payment {rng.choice(['within', 'is due within', 'due'])} {n} days {rng.choice(FROM)}",
        f"Payment {rng.choice(WHEN)}",
        f"Payment by {_method(rng, locale)} {rng.choice(WHEN)}",
        f"Payment {n} days",
        f"Invoices are payable {rng.choice([f'{n} days {rng.choice(FROM)}', f'by the {rng.choice(ORDINALS)} of the following month'])}",
        f"Balance {rng.choice(['due', 'payable'])} {rng.choice(WHEN)}",
        f"A {p}% deposit {rng.choice(['confirms the order', 'is required on acceptance', 'secures the booking'])}, "
        f"with the balance {rng.choice(WHEN)}",
        f"Please pay {rng.choice(['within', 'in'])} {n} days by {_method(rng, locale)}",
        f"Pay by {_method(rng, locale)} {rng.choice(WHEN)}",
    ])


LABELS = ["Terms", "Payment", "Payment terms", "Billing", "Settlement", "Terms of payment", "Account terms", "Pay"]
LEADS = ["Notes:", "Remarks:", "Terms and conditions:", "Conditions:"]


def terms_block(rng: random.Random, locale: str, validity_raw: str | None, payment_word: str, suffix: str = ""
                ) -> tuple[str | None, list[str]]:
    """(payment raw, printed lines) for the validity and payment terms of one v3 document.

    `suffix` (v4) is added to the payment terms when there are any, e.g. an early-payment discount clause, which the
    schema keeps inside payment_terms. It draws nothing from `rng`, so v3 output is unchanged.
    """
    payment_raw, phrase = None, None
    if rng.random() < 0.8:
        style = rng.random()
        if style < 0.25:
            payment_raw = term_value(rng, locale)
            phrase = f"{payment_word} terms: {payment_raw}."
        elif style < 0.6:
            payment_raw = term_value(rng, locale)
            phrase = f"{rng.choice(LABELS)}: {payment_raw}."
        else:
            payment_raw = term_sentence(rng, locale)
            phrase = f"{payment_raw}."
        if suffix:
            payment_raw += suffix
            phrase = phrase[:-1] + suffix + "."
    parts = [p for p in (f"{validity_raw}." if validity_raw else None, phrase) if p]
    if len(parts) == 2 and rng.random() < 0.6:
        if rng.random() < 0.4:
            parts.reverse()
        line = " ".join(parts)
        if rng.random() < 0.25:
            line = f"{rng.choice(LEADS)} {line}"
        return payment_raw, [line]
    return payment_raw, parts


def early_discount(rng: random.Random) -> str:
    """v4: the early-payment discount clause v1 and v2 add to 15% of payment terms ('' otherwise)."""
    if rng.random() < 0.15:
        return f"; {rng.choice(['2', '2.5', '3'])}% discount if paid within {rng.choice([7, 10, 14])} days"
    return ""
