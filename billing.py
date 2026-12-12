
import math

GST_PERCENT = 18
VOLUMETRIC_DIVISOR = 5000
DISCOUNT_SLABS = [(20000, 10), (5000, 5)]


def round_up_kg(weight_kg):
    """Round weight up to the next whole kg. Minimum is 1 kg."""
    return max(1, math.ceil(weight_kg))


def chargeable_weight(actual_kg, length_cm, width_cm, height_cm):
    """Calculate chargeable weight using actual or volumetric weight."""
    volumetric = (
        length_cm * width_cm * height_cm / VOLUMETRIC_DIVISOR
    )
    return round_up_kg(max(actual_kg, volumetric))


def parse_amount(text):
    """Convert amounts like Rs 1,250 into 1250."""
    cleaned = text.replace("Rs", "").replace(",", "").strip()
    return int(cleaned)


def discount_percent(monthly_amount):
    """Calculate discount based on monthly billing slabs."""
    for minimum, percent in DISCOUNT_SLABS:
        if monthly_amount >= minimum:
            return percent
    return 0


def add_line(description, amount, lines=None):
    """Add an invoice line and return the invoice list."""
    if lines is None:
        lines = []

    lines.append({
        "description": description,
        "amount": amount
    })

    return lines


def invoice_total(lines):
    """Calculate subtotal, discount, GST and final total."""
    subtotal = sum(line["amount"] for line in lines)

    discount = subtotal * discount_percent(subtotal) // 100
    taxable = subtotal - discount
    gst = taxable * GST_PERCENT // 100

    return {
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": taxable + gst
    }
