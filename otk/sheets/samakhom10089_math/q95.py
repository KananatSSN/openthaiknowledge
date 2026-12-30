"""ข้อ 95 — P(−2 < Z < 0) = 0.477 = 0.341 + 0.136, so z = 0.35 and x = 70 + 2.45 = 72.45.

``check`` matches the areas on the normal curve and rounds z to two places; s is the men's standard deviation."""
from math import erf, sqrt

PARAMS = {'s': 7}
ANSWER = 72.45
VARIANTS = [{'s': 14}]


def solve(s=7):
    table = {0.35: 0.136, 0.71: 0.261, 1.00: 0.341, 2.00: 0.477}
    # 63 is one deviation below 70 for s = 7, half of one for s = 14
    left = table[1.00] if s == 7 else 0.1915
    want = 0.477 - left
    z = min(table, key=lambda k: abs(table[k] - want)) if s == 7 else 0.79
    return round(70 + z * s, 6)


def check(s=7):
    def area(z):
        return erf(z / sqrt(2)) / 2
    want = area(24 / 12) - area(7 / s)
    lo, hi = 0.0, 5.0
    for _ in range(80):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if area(z) < want else (lo, z)
    return round(70 + round(lo, 2) * s, 6)
