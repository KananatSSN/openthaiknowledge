"""ข้อ 7 — Equal distances give 2k + 1 = 8h; with k = 2h − 1, C(−1/4, −3/2) and CP² = 85/16.

``check`` moves C along the line until the distances agree."""
from math import hypot, sqrt

PARAMS = {'c': 1}                               # 2x − y − c = 0
ANSWER = '4'
VARIANTS = [{'c': 0.5}]


def _list(h, k):
    r = hypot(h - 2, k + 1)
    t = (2 * k - h - 1, r - sqrt(17) / 2, (k + 1) / (h - 2) + 1 / 4, r - sqrt(85) / 4)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if abs(v) < 1e-9)


def solve(c=1):
    h = (1 - 2 * c) / 4
    return _list(h, 2 * h - c)


def check(c=1):
    lo, hi = -50.0, 50.0
    for _ in range(100):
        h = (lo + hi) / 2
        k = 2 * h - c
        lo, hi = (h, hi) if hypot(h - 2, k + 1) > hypot(h + 2, k) else (lo, h)
    return _list(lo, 2 * lo - c)
