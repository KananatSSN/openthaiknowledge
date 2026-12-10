"""ข้อ 11 — 1/x + 1/(4 − x) = 4/(x(4 − x)), so the condition is |x(4 − x)| ≤ 5 with x ≠ 0, 4: x = −1, 1, 2, 3, 5, five integers.

The answer is the count. ``solve`` uses the product; ``check`` evaluates the original with exact fractions."""

from fractions import Fraction

PARAMS = {'n': 4, 'bound': Fraction(4, 5)}
ANSWER = 5
VARIANTS = [{'bound': Fraction(1, 2)}, {'n': 6}, {'bound': Fraction(2, 1)}]


def solve(n=4, bound=Fraction(4, 5)):
    return sum(1 for x in range(-1000, 1001) if x not in (0, n) and abs(x * (n - x)) * bound <= n)


def check(n=4, bound=Fraction(4, 5)):
    return sum(1 for x in range(-1000, 1001) if x not in (0, n) and abs(Fraction(1, x) + Fraction(1, n - x)) >= bound)
