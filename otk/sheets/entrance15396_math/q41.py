"""ข้อ 41 — P₃₃ has z = −0.44 in both schools, so the gap is 0.44·20 = 8.8 marks in น้อย's favour.

``check`` finds z on the normal curve itself."""
from math import erf, sqrt

PARAMS = {'d': 20}                              # how much larger the first standard deviation is
ANSWER = '2'
VARIANTS = [{'d': 10}]


def _pick(gap):                                 # น้อย's mark less แดง's
    return '1' if gap < 0 else {8.8: '2', 2.6: '3'}.get(round(gap, 1), '4')


def solve(d=20):
    return _pick(0.44 * d)


def check(d=20):
    lo, hi = -5.0, 5.0
    for _ in range(80):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if (1 + erf(z / sqrt(2))) / 2 < 0.33 else (lo, z)
    return _pick((60 + 5 * lo) - (60 + (5 + d) * lo))
