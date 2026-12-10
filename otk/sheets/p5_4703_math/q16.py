"""ข้อ 16 — base 24 cm and height half of it (12 cm) give 288 cm² (option 4).

The answer is base × base/2. ``check`` counts half-unit cells (1 × ½) of the rectangle with the same base and height."""

from fractions import Fraction

PARAMS = {'base': 24}
ANSWER = 288
VARIANTS = [{'base': 30}, {'base': 18}, {'base': 15}]


def solve(base=24):
    v = Fraction(base) * Fraction(base, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(base=24):
    v = Fraction(sum(1 for _ in range(base) for _ in range(base)), 2)
    return int(v) if v.denominator == 1 else float(v)
