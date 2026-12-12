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

def test_merge_sort_is_stable():
    items = [("A", 2), ("B", 1), ("C", 2)]

    result = algorithms.merge_sort(
        items, key=lambda item: item[1]
    )

    assert result == [("B", 1), ("A", 2), ("C", 2)]
    assert items == [("A", 2), ("B", 1), ("C", 2)]

def test_find_duplicates():
    assert algorithms.find_duplicates(
        ["A", "B", "A", "C", "B"]
    ) == ["A", "B"]

    assert algorithms.find_duplicates(
        ["A", "B", "C"]
    ) == []

def test_top_k_heaviest():
    parcels = [
        ("A", 5),
        ("B", 10),
        ("C", 7),
        ("D", 10)
    ]

    assert algorithms.top_k_heaviest(parcels, 2) == ["B", "D"]
    assert algorithms.top_k_heaviest(parcels, 0) == []
    assert algorithms.top_k_heaviest(parcels, 10) == ["B", "D", "C", "A"]

def test_build_graph():
    roads = [
        ("Trichy", "Madurai", 120),
        ("Trichy", "Salem", 90)
    ]

    graph = algorithms.build_graph(roads)

    assert graph["Trichy"]["Madurai"] == 120
    assert graph["Madurai"]["Trichy"] == 120
    assert graph["Trichy"]["Salem"] == 90
    assert graph["Salem"]["Trichy"] == 90

def test_shortest_route():
    roads = [
        ("Trichy", "Salem", 90),
        ("Salem", "Madurai", 150),
        ("Trichy", "Madurai", 120),
        ("Madurai", "Dindigul", 65),
        ("Ramanathapuram", "Rameswaram", 55)
    ]

    graph = algorithms.build_graph(roads)

    distance, route = algorithms.shortest_route(
        graph, "Trichy", "Dindigul"
    )

    assert distance == 185
    assert route == ["Trichy", "Madurai", "Dindigul"]

    assert algorithms.shortest_route(
        graph, "Trichy", "Trichy"
    ) == (0, ["Trichy"])

    assert algorithms.shortest_route(
        graph, "Trichy", "Rameswaram"
    ) == (None, [])

def test_make_parcel_rejects_invalid_weight():
    with pytest.raises(ValueError):
        models.make_parcel(
            "VPS1001",
            "Sri Ganesh Stores",
            "Madurai",
            0,
            "standard"
        )