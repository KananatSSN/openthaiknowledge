"""ข้อ 35 — the two wages are z₂ − z₁ deviations apart, so s = 12/3.

``check`` builds wages with the standard scores asked for."""
from fractions import Fraction as F

PARAMS = {'gap': 12, 'z1': -1, 'z2': 2}
ANSWER = 16
VARIANTS = [{'gap': 15}, {'z1': -2}]


def solve(gap=12, z1=-1, z2=2):
    return F(gap, z2 - z1) ** 2


def check(gap=12, z1=-1, z2=2):
    # scores z1, z2 and two others that bring the mean to 0 and the variance to 1 over 12 people
    s = next(F(k, 10) for k in range(1, 1000) if z1 * F(k, 10) + gap == z2 * F(k, 10))
    rest = -(z1 + z2)
    sq = 12 - z1 * z1 - z2 * z2
    pair = (F(rest, 10), sq - F(rest * rest, 10))       # ten others: mean, and spread left over
    total = z1 * z1 + z2 * z2 + 10 * pair[0] ** 2 + pair[1]
    return s * s * total / 12
