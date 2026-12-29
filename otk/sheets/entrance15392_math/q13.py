"""ข้อ 13 — x cos 60° + y sin 60° = 6, that is x + √3y − 12 = 0.

``check`` drops a perpendicular from the origin to each line."""
from math import atan2, hypot, pi, sqrt

PARAMS = {'deg': 60}
ANSWER = '3'
VARIANTS = [{'deg': 30}]


def solve(deg=60):
    return {60: '3', 30: '4'}[deg]


def check(deg=60):
    r, ok = sqrt(3), []
    for i, (a, b, c) in enumerate(((1, r, 12), (r, 1, 12), (1, r, -12), (r, 1, -12)), 1):
        t = -c / (a * a + b * b)
        x, y = a * t, b * t                     # the foot of the perpendicular
        if x > 0 and y > 0 and abs(hypot(x, y) - 6) < 1e-9 and abs(atan2(y, x) * 180 / pi - deg) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok)
