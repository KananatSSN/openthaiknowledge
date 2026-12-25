"""ข้อ 40 — the shares are 20, 20, 30, 20, 10%. The mean 4 gives a = 4, and the variance is 23 − 16 = 7.

``mean`` is the 4. ``check`` finds a by trial on a data set of ten numbers."""
from fractions import Fraction

PARAMS = {'mean': 4}
ANSWER = 7
VARIANTS = [{'mean': Fraction(37, 10)}, {'mean': Fraction(43, 10)}, {'mean': Fraction(97, 25)}]


def solve(mean):
    a = (mean - Fraction(28, 10)) / Fraction(3, 10)
    return Fraction(2 * 1 + 2 * 4 + 2 * 36 + 100, 10) + Fraction(3, 10) * a * a - mean * mean


def check(mean):
    for k in range(200, 601):
        data = [1, 1, 2, 2] + [Fraction(k, 100)] * 3 + [6, 6, 10]
        if sum(data) == 10 * mean:
            return sum((x - mean) ** 2 for x in data) / Fraction(10)
    return None
