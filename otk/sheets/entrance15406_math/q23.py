"""ข้อ 23 — x² ≥ 8 · 31/60 = 4.13, so x = 3, and 7 < 9 < 11.

``check`` counts upwards with whole numbers."""
from fractions import Fraction as F

PARAMS = {'d': 8}
ANSWER = '3'
VARIANTS = [{'d': 40}]


def _pick(x):
    t = (5 < 3 * x + 2 < 11, 17 <= 3 * x + 2 < 20, 7 < 2 * x + 3 < 11, 11 <= 2 * x + 3 < 13)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'


def solve(d=8):
    q = d * (F(11, 12) - F(2, 5))
    x = int(float(q) ** 0.5)
    return _pick(x if x * x >= q else x + 1)


def check(d=8):
    x = 1
    while 55 * d > 24 * d + 60 * x * x:
        x += 1
    return _pick(x)
