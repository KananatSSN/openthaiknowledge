"""ข้อ 1 — p(3) = 18 leaves k(9 − k²) = 0, so k = −3; then p(−1/2) = −1/8 − 1 + 27 = 207/8.

``check`` tries every negative whole k with exact fractions."""
from fractions import Fraction

PARAMS = {'at': 3, 'rem': 18}
ANSWER = Fraction(207, 8)
VARIANTS = [{'at': 2, 'rem': 4}, {'at': 4, 'rem': 48}, {'at': 5, 'rem': 100}]


def solve(at=3, rem=18):
    assert rem == at ** 3 - at ** 2              # then at²·k = k³
    k = -at
    return Fraction(-1, 8) + Fraction(k - 1, 4) - k ** 3


def check(at=3, rem=18):
    def p(x, k):
        return x ** 3 + (k - 1) * x ** 2 - k ** 3
    k, = [k for k in range(-60, 0) if p(at, k) == rem]
    return p(Fraction(-1, 2), k)
