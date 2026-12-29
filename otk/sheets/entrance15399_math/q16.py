"""ข้อ 16 — sin θ = 0.6, so sec θ + cosec θ = 5/4 + 5/3 = 35/12.

``check`` works each statement out."""
from math import acos, cos, pi, sin

PARAMS = {'c': 0.8}                             # cos θ in statement 2
ANSWER = '2'
VARIANTS = [{'c': 0.28}]


def solve(c=0.8):
    s = (1 - c * c) ** 0.5
    return '2' if abs(1 / c + 1 / s - 35 / 12) < 1e-9 else 'ไม่มี'


def check(c=0.8):
    one = all(sin(t) >= cos(t) for t in (3 * pi / 2 + k * pi / 40 for k in range(21)))
    t = acos(c)
    two = abs(1 / cos(t) + 1 / sin(t) - 35 / 12) < 1e-9
    u = [v for v in (k * pi / 1800 for k in range(3600)) if abs(cos(v) - 0.56) < 2e-3]
    three = all(sin(v) > 0 for v in u)          # quadrants 1 and 2 are above the X axis
    return ', '.join(str(i) for i, v in enumerate((one, two, three, abs(cos(pi / 4) + sin(pi / 4) - 1) < 1e-9), 1) if v) or 'ไม่มี'
