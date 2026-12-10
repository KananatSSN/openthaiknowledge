"""ข้อ 3 — พัดลม 5 ตัว × 4,500 บาท: member 10%, Dec–Feb fans 25% and more than 3 units 5% all apply; read as successive
discounts, then VAT 7%, then the 2% credit-card surcharge: 22,500 × 0.90 × 0.75 × 0.95 × 1.07 × 1.02 = 15,746.85 บาท.

The answer is that total. ``check`` applies each step as an amount added or taken off in turn."""


PARAMS = {"price": 4500.0, "units": 5}
ANSWER = 22500 * 0.9 * 0.75 * 0.95 * 1.07 * 1.02
VARIANTS = [{"units": 3}, {"price": 12000.0}, {"units": 1, "price": 900.0}]
TOL = 1e-6
NOTE = 'The transcriber left this blank: the paper does not say whether the discounts add or apply in turn. Recorded with successive discounts, then VAT, then the card surcharge.'

def _DISCOUNTS(units):
    """Member 10% and fan in January 25% always apply; more than 3 units adds 5%."""
    return (0.10, 0.25) + ((0.05,) if units > 3 else ())


def solve(price=4500.0, units=5):
    rate = 1.0
    for d in _DISCOUNTS(units):
        rate *= 1 - d
    return price * units * rate * 1.07 * 1.02


def check(price=4500.0, units=5):
    amount = price * units
    for d in _DISCOUNTS(units):
        amount -= amount * d
    amount += amount * 0.07
    amount += amount * 0.02
    return amount
