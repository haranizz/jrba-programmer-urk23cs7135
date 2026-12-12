import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

# ---- my own tests below ----

def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(6, 20, 20, 20) == 6

def test_parse_amount():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980

def test_discount_percent():
    assert billing.discount_percent(20000) == 10
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(4000) == 0

def test_add_line_creates_separate_lists():
    a = billing.add_line("A", 100)
    b = billing.add_line("B", 200)

    assert len(a) == 1
    assert len(b) == 1
    assert a is not b

def test_invoice_total_includes_first_line():
    result = billing.invoice_total([
        {"description": "A", "amount": 100},
        {"description": "B", "amount": 200}
    ])

    assert result == {
        "subtotal": 300,
        "discount": 0,
        "gst": 54,
        "total": 354
    }
