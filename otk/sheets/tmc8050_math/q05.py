"""ข้อ 5 — 100 − √9999 = 1/(100 + √9999) ≈ 1/199.995, nearest to 1/200.

``check`` measures the distances with exact squares; v is the number under the root."""
from fractions import Fraction
from math import isqrt

PARAMS = {'v': 9999}
ANSWER = '1/200'
VARIANTS = [{'v': 9998.8}]


def solve(v=9999):
    d = (10000 - v) / 200 + (10000 - v) ** 2 / 8e6
    options = {'0.004': 0.004, '0.006': 0.006, '1/201': 1 / 201, '1/200': 1 / 200, '1/199': 1 / 199}
    return min(options, key=lambda k: abs(options[k] - d))


def check(v=9999):
    scale = 10 ** 15
    root = Fraction(isqrt(int(Fraction(str(v)) * scale * scale)), scale)
    options = {'0.004': Fraction(4, 1000), '0.006': Fraction(6, 1000), '1/201': Fraction(1, 201), '1/200': Fraction(1, 200),
               '1/199': Fraction(1, 199)}
    return min(options, key=lambda k: abs(options[k] - (100 - root)))
