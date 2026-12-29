"""ข้อ 16 — (x + 3)² = x(x + 6) means 9 = 0, so no x fits.

The terms are x, x + a, x + b. ``check`` tries sixths of whole numbers."""
from fractions import Fraction

PARAMS = {'a': 3, 'b': 6}
ANSWER = 0
VARIANTS = [{'b': 9}, {'a': 2, 'b': 8}, {'a': 5, 'b': 10}]


def solve(a=3, b=6):
    if b == 2 * a:
        return 0
    x = Fraction(a * a, b - 2 * a)
    return int(x != 0 and x + a != 0 and x + b != 0)


def check(a=3, b=6):
    found = 0
    for k in range(-1200, 1201):
        x = Fraction(k, 6)
        t = (x, x + a, x + b)
        found += all(t) and t[1] / t[0] == t[2] / t[1]
    return found
