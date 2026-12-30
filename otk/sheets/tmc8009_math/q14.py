"""ข้อ 14 — The terms are 1/n + 1/(n + 1), so the sum is 1 − 1/(2k + 1) > 100/101 gives 2k > 100: k = 51 = 3 · 17.

``check`` adds the fractions; n is the 100."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 51
VARIANTS = [{'n': 61}]


def solve(n=100):
    return n // 2 + 1


def check(n=100):
    s, k = Fraction(0), 0
    while True:
        k += 1
        s += Fraction(4 * k - 1, (2 * k - 1) * 2 * k) - Fraction(4 * k + 1, 2 * k * (2 * k + 1))
        if s > Fraction(n, n + 1):
            return k

