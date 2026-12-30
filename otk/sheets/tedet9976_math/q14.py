"""ข้อ 14 — 6.7, 4.1 and 7.6 m.

``check`` works in tenths; a is the jump of A in tenths of a metre."""
from fractions import Fraction

PARAMS = {'a': 67}
ANSWER = 1
VARIANTS = [{'a': 71}]


def solve(a=67):
    first = Fraction(a, 10)
    second = first - 2 - Fraction(3, 5)
    best = max(first, second, second + 3 + Fraction(1, 2))
    whole = best.numerator // best.denominator
    return whole - 10 * (best - whole)


def check(a=67):
    b = a - 26
    c = b + 35
    x, y = divmod(max(a, b, c), 10)
    return x - y

