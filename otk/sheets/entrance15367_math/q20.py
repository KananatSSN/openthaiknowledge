"""ข้อ 20 — the radius is |3 − 8 + 13|/5 = 8/5, so (1, 2 − 8/5) is on the circle.

``check`` finds the nearest point of the line."""
from math import hypot

PARAMS = {'y': 4}                               # the line goes through (1, y)
ANSWER = '1'
VARIANTS = [{'y': 3.5}]
_P = ((1, 0.4), (1, 3.2), (-2.6, 2), (0.6, 2))


def solve(y=4):
    r = abs(y - 2) * 4 / 5
    return ', '.join(str(i) for i, p in enumerate(_P, 1) if abs((p[0] - 1) ** 2 + (p[1] - 2) ** 2 - r * r) < 1e-9) or 'ไม่มี'


def check(y=4):
    lo, hi = -50.0, 50.0

    def far(t):
        return hypot(t, y + 0.75 * t - 2)
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if far(a) < far(b) else (a, hi)
    return ', '.join(str(i) for i, p in enumerate(_P, 1) if abs(hypot(p[0] - 1, p[1] - 2) - far(lo)) < 1e-6) or 'ไม่มี'
