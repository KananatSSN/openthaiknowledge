"""ข้อ 14 — 22 − 15 = 7 with x = 16 and y = 25.

``check`` tests all pairs with exact integer arithmetic; m is the 500."""
from math import isqrt

PARAMS = {'m': 500}
ANSWER = 41
VARIANTS = [{'m': 540}]


def solve(m=500):
    # an integer difference needs two square numbers
    r, s = isqrt(m - 1), isqrt(200) + 1
    return (m - r * r) + (s * s - 200)


def check(m=500):
    best = {}
    for y in range(1, m - 200):
        for d in range(1, 12):               # 500 - x = 200 + y + d*d + 2*d*root
            four = 4 * d * d * (200 + y)
            if isqrt(four) ** 2 == four:
                x = m - 200 - y - d * d - isqrt(four)
                if x >= 1:
                    best.setdefault(d, []).append(x + y)
    out = best[max(best)]
    return out[0] if len(out) == 1 else None

