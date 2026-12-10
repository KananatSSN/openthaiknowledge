"""ข้อ 5 — mushrooms 60, chicken 135, galangal 0.2 × 45 = 9, lemongrass 7.50, shallots 39.50, chillies 0.1 × 150 = 15 (lime leaves and
coriander are at home): 266 baht.

The answer is the cost. Prices are in satang per kilogram (or per bundle) and amounts in grams. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'items': ((20000, 300), (9000, 1500), (4500, 200), (7900, 500), (15000, 100)), 'bundle': 750}
ANSWER = 266
VARIANTS = [{'bundle': 1000}, {'items': ((20000, 400), (9000, 1500), (4500, 200), (7900, 500), (15000, 100))}, {'items': ((20000, 300), (9000, 1000), (4500, 200), (7900, 500), (15000, 100))}]
NOTE = "Galangal is half the chicken's price and chillies 0.75 of the mushrooms', as the stem says."


def solve(items=((20000, 300), (9000, 1500), (4500, 200), (7900, 500), (15000, 100)), bundle=750):
    v = sum(Fraction(p * g, 1000) for p, g in items) + bundle
    v /= 100
    return int(v) if v.denominator == 1 else float(v)


def check(items=((20000, 300), (9000, 1500), (4500, 200), (7900, 500), (15000, 100)), bundle=750):
    v = sum(p / 100 * g / 1000 for p, g in items) + bundle / 100
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 6)
