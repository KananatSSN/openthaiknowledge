"""ข้อ 20 — 3.50 kg at 115 baht a kilogram cost 402.50 baht (option 3).

The answer is price × weight in baht. ``check`` prices the weight 10 g at a time (each 10 g costs price/100) and adds up."""

from fractions import Fraction

PARAMS = {'price': 115, 'kg': 3.5}
ANSWER = 402.5
VARIANTS = [{'kg': 2.5}, {'price': 120}, {'price': 96, 'kg': 4.25}]


def solve(price=115, kg=3.5):
    v = price * Fraction(str(kg))
    return int(v) if v.denominator == 1 else float(v)


def check(price=115, kg=3.5):
    t = Fraction(0)
    for _ in range(round(kg * 100)):
        t += Fraction(price, 100)
    return int(t) if t.denominator == 1 else float(t)
