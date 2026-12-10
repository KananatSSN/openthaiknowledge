"""ข้อ 6 — 30 kg at 150 baht cost 4,500 baht; a 5% loss is 225 baht (option 1).

The answer is the loss for price per kg, kilograms and loss percent. ``check`` adds the loss kilogram by kilogram."""

from fractions import Fraction

PARAMS = {'price': 150, 'kg': 30, 'p': 5}
ANSWER = 225
VARIANTS = [{'p': 8}, {'kg': 40}, {'price': 120, 'kg': 25, 'p': 12}]


def solve(price=150, kg=30, p=5):
    v = Fraction(price * kg * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(price=150, kg=30, p=5):
    v = Fraction(0)
    for _ in range(kg):
        v += Fraction(price * p, 100)
    return int(v) if v.denominator == 1 else float(v)
