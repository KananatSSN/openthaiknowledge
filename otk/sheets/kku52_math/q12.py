"""ข้อ 12 — the tallest tube is 6 cm on a 22 cm² base: 132 cm³.

The answer is its volume. ``check`` tries every h."""

from fractions import Fraction

PARAMS = {'water': 330, 'base': 22, 'n': 3}
ANSWER = 132
VARIANTS = [{'water': 462}, {'n': 2, 'water': 198}, {'base': 11}]


def solve(water=330, base=22, n=3):
    h = Fraction(water, base * n) + Fraction(n - 1, 2)
    v = base * h
    return int(v) if v.denominator == 1 else float(v)


def check(water=330, base=22, n=3):
    for h in range(n, 1000):
        if base * sum(h - k for k in range(n)) == water:
            return base * h
    return None
