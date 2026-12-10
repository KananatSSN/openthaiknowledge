"""ข้อ 1.11 — 78 + 4n = 142 gives n = 16, and 78 × 16 = 1,248.

The answer is the correct product. ``check`` tries n."""

from fractions import Fraction

PARAMS = {'a': 78, 'k': 4, 'got': 142}
ANSWER = 1248
VARIANTS = [{'got': 158}, {'k': 2}, {'a': 50, 'got': 90}]


def solve(a=78, k=4, got=142):
    n = Fraction(got - a, k)
    v = a * n
    return int(v) if v.denominator == 1 else float(v)


def check(a=78, k=4, got=142):
    return next((a * n for n in range(0, 10 ** 4) if a + k * n == got), None)
