"""ข้อ 14 — E has centre (−1, 2), foci 1 above and below and b² = 5, so H is (y − 2)² − (x + 1)²/5 = 1.

``check`` puts points of H into the options."""
from math import cos, sqrt, tan

PARAMS = {'k': -4}                              # the constant of E
ANSWER = '2'
VARIANTS = [{'k': 20}]
_O = ((1, -5, -2, -20, 14), (1, -5, 2, 20, -14), (1, -5, 2, 20, -18), (5, -1, -2, 20, 18))


def solve(k=-4):
    s = (26 - k) / 30                           # x² + 2x + 1 − 5(y² − 4y + 4) + 5s = 0
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o[:4] == (1, -5, 2, 20) and abs(o[4] - (5 * s - 19)) < 1e-9)


def check(k=-4):
    a2, b2 = (26 - k) / 5, (26 - k) / 6
    a, b = sqrt(a2 - b2), sqrt(min(a2, b2))
    pts = [(-1 + b * tan(t), 2 + s * a / cos(t)) for t in (0, 0.5, 1.2) for s in (1, -1)]
    return ', '.join(str(i) for i, (p, q, d, e, f) in enumerate(_O, 1)
                     if all(abs(p * x * x + q * y * y + d * x + e * y + f) < 1e-9 for x, y in pts))
