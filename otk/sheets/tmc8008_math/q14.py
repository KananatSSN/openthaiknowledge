"""ข้อ 14 — A + B is the whole sum of 1/(k(k + 1)) for k = 1 to 99: 1 − 1/100 = 0.99.

``check`` adds the two sums; n is the 100."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 0.99
VARIANTS = [{'n': 50}]


def solve(n=100):
    return 1 - 1 / n


def check(n=100):
    a = sum(Fraction(1, k * (k + 1)) for k in range(1, n, 2))
    b = sum(Fraction(1, k * (k + 1)) for k in range(2, n - 1, 2))
    return float(a + b)

