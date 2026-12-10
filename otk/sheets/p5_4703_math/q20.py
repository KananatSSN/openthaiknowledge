"""ข้อ 20 — a square with perimeter 60 cm has side 15 cm and area 225 cm² (option 2).

The answer is (P/4)². ``check`` counts unit squares."""

from fractions import Fraction

PARAMS = {'P': 60}
ANSWER = 225
VARIANTS = [{'P': 48}, {'P': 100}, {'P': 36}]


def solve(P=60):
    v = Fraction(P, 4) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(P=60):
    s = P // 4
    return sum(1 for _ in range(s) for _ in range(s))
