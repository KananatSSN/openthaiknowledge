"""ข้อ 8 — (250 ÷ 25) × 2 = 20 cm (option 2).

The answer is the base. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` tries bases."""

from fractions import Fraction

PARAMS = {'h': 25, 'A': 250}
ANSWER = 20
VARIANTS = [{'A': 300}, {'h': 20}, {'h': 12, 'A': 54}]


def solve(h=25, A=250):
    v = Fraction(2 * A, h)
    return int(v) if v.denominator == 1 else float(v)


def check(h=25, A=250):
    for b in range(1, 100000):
        if b * h == 2 * A:
            return b
    return 2 * A / h
