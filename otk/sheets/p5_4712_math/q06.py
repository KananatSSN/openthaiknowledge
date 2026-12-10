"""ข้อ 6 — 12 boxes of 1.25 litres hold 15 litres = 15,000 cm³ (option 3).

The answer is the total in cubic centimetres. ``check`` adds box by box in millilitres."""

from fractions import Fraction

PARAMS = {'litres': 1.25, 'k': 12}
ANSWER = 15000
VARIANTS = [{'k': 8}, {'litres': 1.5}, {'litres': 0.75, 'k': 20}]


def solve(litres=1.25, k=12):
    v = Fraction(str(litres)) * 1000 * k
    return int(v) if v.denominator == 1 else float(v)


def check(litres=1.25, k=12):
    t = 0
    for _ in range(k):
        t += round(litres * 1000)
    return t
