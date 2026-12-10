"""ข้อ 18 — swapping the coins adds 5(f − t) = 30 baht, so f − t = 6 with f + t = 20: Korn has 7 ten-baht coins.

The answer is Korn's ten-baht coins. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'n': 20, 'more': 30}
ANSWER = 7
VARIANTS = [{'more': 40}, {'n': 24}, {'n': 10, 'more': 10}]


def solve(n=20, more=30):
    v = Fraction(n - Fraction(more, 5), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(n=20, more=30):
    return next(t for t in range(n + 1) if (t * 5 + (n - t) * 10) - ((n - t) * 5 + t * 10) == more)
