"""ข้อ 11 — 4 · 6/5. The answer is the option number.

``check`` divides every option; n is the bound."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 4
VARIANTS = [{'n': 2}]


def solve(n=5):
    o = [(2, 5), (20, 9), (2, 15), (24, 5), (6, 5)]
    return [Fraction(*x) for x in o].index((n - 1) * Fraction(6, 5)) + 1


def check(n=5):
    o = [(2, 5), (20, 9), (2, 15), (24, 5), (6, 5)]
    fits = [(a / b, k) for k, (a, b) in enumerate(o, 1) if 5 * a % (6 * b) == 0 and 5 * a // (6 * b) < n]
    return max(fits)[1]

