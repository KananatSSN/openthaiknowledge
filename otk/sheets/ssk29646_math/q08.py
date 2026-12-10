"""ข้อ 1.8 — 30² + b² = (b + 10)² gives b = 40: area 1200 cm².

The answer is the area. ``check`` tries every b."""

from fractions import Fraction

PARAMS = {'side': 30, 'more': 10}
ANSWER = 1200
VARIANTS = [{'side': 40}, {'more': 20}, {'side': 20, 'more': 8}]


def solve(side=30, more=10):
    b = Fraction(side * side - more * more, 2 * more)
    v = side * b
    return int(v) if v.denominator == 1 else float(v)


def check(side=30, more=10):
    for i in range(1, 10 ** 5):
        b = i / 4
        if abs(side * side + b * b - (b + more) ** 2) < 1e-9:
            return int(round(side * b)) if abs(side * b - round(side * b)) < 1e-9 else side * b
    return None
