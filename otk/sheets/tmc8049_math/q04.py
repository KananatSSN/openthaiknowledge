"""ข้อ 4 — √9999 − 100 = −1/(100 + √9999) ≈ −0.005000125, nearest to −0.005.

``check`` measures the distances with exact squares; v is the number under the root."""
from fractions import Fraction
from math import isqrt

PARAMS = {'v': 9999}
ANSWER = '−0.005'
VARIANTS = [{'v': 9998.995}]


def solve(v=9999):
    d = (10000 - v) / 200 + (10000 - v) ** 2 / 8e6
    options = {'−1/199': 1 / 199, '−1/201': 1 / 201, '−0.006': 0.006, '−0.005': 0.005, '−0.004': 0.004}
    return min(options, key=lambda k: abs(options[k] - d))


def check(v=9999):
    scale = 10 ** 15
    root = Fraction(isqrt(int(Fraction(str(v)) * scale * scale)), scale)
    options = {'−1/199': Fraction(-1, 199), '−1/201': Fraction(-1, 201), '−0.006': Fraction(-6, 1000), '−0.005': Fraction(-5, 1000),
               '−0.004': Fraction(-4, 1000)}
    return min(options, key=lambda k: abs(options[k] - (root - 100)))
