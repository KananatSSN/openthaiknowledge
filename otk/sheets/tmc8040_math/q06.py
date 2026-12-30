"""ข้อ 6 — DF = 8; the areas are DEF : GHI = 4 : 1, so the sides are 2 : 1 and GI = 4.

``check`` computes the areas; m is the 8 times."""
from math import sqrt

PARAMS = {'m': 8}
ANSWER = 4
VARIANTS = [{'m': 32}]


def solve(m=8):
    return 8 / sqrt(m / 2)


def check(m=8):
    df = sqrt(17 * 17 - 15 * 15)
    area = 2 * (15 * df / 2) / m
    # GH = 15k, GI = df · k
    lo, hi = 0.0, 5.0
    for _ in range(200):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if 15 * k * df * k / 2 < area else (lo, k)
    return round(df * lo, 9)
