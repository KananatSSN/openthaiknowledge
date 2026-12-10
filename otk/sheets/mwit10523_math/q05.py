"""ข้อ 5 — 1.5 kg pork at 50, 6 croissants at 30, 4 boxes of milk at 180 a dozen, 5 kg fruit at 25: 75 + 180 + 60 + 125 = 440, less 12% is 387.2
baht (option 3).

The answer is the price paid. ``check`` works in satang with the milk priced per box.
"""

from fractions import Fraction

PARAMS = {"qty": (Fraction(3, 2), 6, Fraction(4, 12), 5), "price": (50, 30, 180, 25), "off": 12}
ANSWER = 387.2
VARIANTS = [{"off": 0}, {"qty": (Fraction(1), 6, Fraction(4, 12), 3)}, {"off": 25}]
TOL = 1e-9


def solve(qty=(Fraction(3, 2), 6, Fraction(4, 12), 5), price=(50, 30, 180, 25), off=12):
    total = sum(Fraction(q) * p for q, p in zip(qty, price))
    return float(total * (100 - off) / 100)


def check(qty=(Fraction(3, 2), 6, Fraction(4, 12), 5), price=(50, 30, 180, 25), off=12):
    satang = 0
    for q, p in zip(qty, price):
        satang += int(Fraction(q) * p * 100)
    return satang * (100 - off) // 100 / 100
