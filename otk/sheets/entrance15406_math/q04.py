"""ข้อ 4 — 3/2 + ½(cos 2A + cos(120° + 2A) + cos(120° − 2A)) = 3/2.

``check`` tests angles."""
from math import cos, radians

PARAMS = {'d': 60}
ANSWER = '2'
VARIANTS = [{'d': 90}]


def solve(d=60):
    # the sum is 3/2 + ½ cos 2A (1 + 2 cos 2d)
    return '2' if abs(1 + 2 * cos(radians(2 * d))) < 1e-9 else 'ไม่มี'


def check(d=60):
    ok = {'1', '2', '3', '4', '5'}
    for a in (10, 37, 100):
        v = sum(cos(radians(x)) ** 2 for x in (a, d + a, d - a))
        c = cos(radians(a))
        for i, o in enumerate((1, 1.5, 3 * c * c, 1.5 * c * c, -2 * c), 1):
            if abs(o - v) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
