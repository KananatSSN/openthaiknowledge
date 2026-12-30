"""ข้อ 67 — The sums grow like n², so d = 2a and the terms are a(2n − 1): 13/39 = 1/3.

``check`` finds d from the sums and builds the series; m is the number of the first term asked for."""
from fractions import Fraction

PARAMS = {'m': 7}
ANSWER = 1 / 3
VARIANTS = [{'m': 5}]


def solve(m=7):
    return (2 * m - 1) / 39


def check(m=7):
    def terms(d):
        return [Fraction(1) + k * d for k in range(30)]
    for k in range(-60, 61):
        d = Fraction(k, 4)
        t = terms(d)
        if all(sum(t[:r]) * s * s == sum(t[:s]) * r * r for r in range(1, 12) for s in range(1, 12)):
            return float(t[m - 1] / t[19])
    raise ValueError('no series')
