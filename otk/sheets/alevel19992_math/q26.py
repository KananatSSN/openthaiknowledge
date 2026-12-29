"""ข้อ 26 — The slope is (5 − 3)/2 = 1, so f(x) = x + 3 and f(6) = 9.

``check`` continues the straight line from f(2) in equal steps."""
from fractions import Fraction

PARAMS = {'f0': 3, 'f2': 5, 'x': 6}
ANSWER = 9
VARIANTS = [{'f0': 1}, {'f2': 9}, {'x': 10}]


def solve(f0=3, f2=5, x=6):
    return f0 + Fraction(f2 - f0, 2) * x


def check(f0=3, f2=5, x=6):
    a, b = f0, f2                                # f(0), f(2), f(4), …
    for _ in range(x // 2 - 1):
        a, b = b, 2 * b - a
    return b
