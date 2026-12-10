"""ข้อ 34 — (1/3)(32·10)(12) = 1280 (option 1).

The answer is the volume. ``check`` sums thin slices."""

from fractions import Fraction

PARAMS = {'a': 32, 'b': 10, 'h': 12}
ANSWER = 1280
VARIANTS = [{'h': 9}, {'a': 20}, {'a': 6, 'b': 4, 'h': 5}]
TOL = 1e-6


def solve(a=32, b=10, h=12):
    v = Fraction(a * b * h, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(a=32, b=10, h=12):
    N = 100000
    v = sum(a * b * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
