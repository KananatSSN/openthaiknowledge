"""ข้อ 2 — The top is a + 3/4 and the bottom 5·8 + 2 = 42, so a = 21 − 3/4 = 81/4.

``check`` halves an interval for a with the powers as printed."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 2, 'value': (1, 2)}
ANSWER = Fraction(81, 4)
VARIANTS = [{'p': 3}, {'q': 8}, {'value': (1, 4)}]


def solve(p=5, q=2, value=(1, 2)):
    return Fraction(*value) * (8 * p + q) - Fraction(3, 4)


def check(p=5, q=2, value=(1, 2)):
    def left(a):
        return (a ** -0.5 * a ** 1.5 + 16 ** -0.5 * 27 ** (1 / 3)) / (p * 0.5 ** -3 + q * 0.5 ** 0)
    lo, hi = 1e-9, 1e4
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if left(mid) < value[0] / value[1] else (lo, mid)
    return lo
