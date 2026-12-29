"""ข้อ 8 — A and B are (∓2p, p); the slopes from (x, x²/4p) are (x ∓ 2p)/4p, 1 apart.

``check`` tries several p and C."""
from math import sqrt

PARAMS = {'m': 1}                               # AB is at the height mp
ANSWER = 1
VARIANTS = [{'m': 16}]


def solve(m=1):
    return sqrt(m)


def check(m=1):
    s = set()
    for p in (0.5, 1, 3):
        x = 2 * p * sqrt(m)
        for c in (-7, 0.3, 5):
            y = c * c / (4 * p)
            s.add(round(abs((y - m * p) / (c + x) - (y - m * p) / (c - x)), 9))
    return s.pop() if len(s) == 1 else None
