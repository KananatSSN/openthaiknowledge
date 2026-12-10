"""ข้อ 11 — 400 bricks of 8 × 15 cm² cover 48000 cm² = 4.8 m² (option 3).

The answer is the area in m². ``check`` converts each brick to m² first."""

from fractions import Fraction

PARAMS = {'a': 8, 'b': 15, 'n': 400}
ANSWER = 4.8
VARIANTS = [{'n': 500}, {'a': 10}, {'a': 6, 'b': 20, 'n': 250}]
TOL = 1e-9


def solve(a=8, b=15, n=400):
    v = Fraction(a * b * n, 10000)
    return int(v) if v.denominator == 1 else float(v)


def check(a=8, b=15, n=400):
    return n * (a / 100) * (b / 100)
