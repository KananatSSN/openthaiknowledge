"""ข้อ 74 — Half of 95% is 0.4750, so z = 1.96 and k = 196 grams.

``check`` integrates the normal curve and picks the k that matches; s is the standard deviation."""
from math import erf, sqrt

PARAMS = {'s': 100}
ANSWER = 196
VARIANTS = [{'s': 50}]


def solve(s=100):
    table = {1.94: 0.4738, 1.95: 0.4744, 1.96: 0.4750, 1.97: 0.4756}
    return round(next(z for z, a in table.items() if a == 0.95 / 2) * s, 6)


def check(s=100):
    return min(range(1, 5 * s), key=lambda k: abs(erf(k / s / sqrt(2)) - 0.95))
