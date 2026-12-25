"""ข้อ 7 — y = 2 − 10/(x² + 1), so x² + 1 divides 10: x = 0, ±1, ±2, ±3 with y = −8, −3, 0, 1. D − R = {−1, 2, −2, 3}, less −3: D is
{0, ±1, ±2, ±3} and four of them are left.

The rule is (2x² − ``c``)/(x² + 1). ``check`` tries whole numbers."""
from fractions import Fraction

PARAMS = {'c': 8}
ANSWER = 4
VARIANTS = [{'c': 0}, {'c': 3}, {'c': 24}]


def solve(c):
    n = c + 2
    D = {s * x for x in range(n + 1) if n % (x * x + 1) == 0 for s in (1, -1)}
    return len(D - {2 - n // (x * x + 1) for x in D})


def check(c):
    pairs = [(x, Fraction(2 * x * x - c, x * x + 1)) for x in range(-200, 201)]
    pairs = [(x, y) for x, y in pairs if y.denominator == 1]
    return len({x for x, _ in pairs} - {int(y) for _, y in pairs})
