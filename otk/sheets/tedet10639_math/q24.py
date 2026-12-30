"""ข้อ 24 — n = 6: the squares have the sides 12 and 9.

``check`` tries every n; m is the 87."""
from math import isqrt

PARAMS = {'m': 87}
ANSWER = 27
VARIANTS = [{'m': 42}]


def solve(m=87):
    for k in range(1, 100):
        n = 6 * k * k
        if 0 < m - n and isqrt(m - n) ** 2 == m - n:
            return isqrt(m - n) * (12 * k - isqrt(m - n))
    return None


def check(m=87):
    out = []
    for big in range(1, 60):
        for small in range(1, big):
            if big * big % 24 == 0 and small * small == m - big * big // 24:
                out.append(big * (big + small) - big * big - small * small)
    return out[0] if len(out) == 1 else None

