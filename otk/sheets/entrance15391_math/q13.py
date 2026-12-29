"""ข้อ 13 — cos 75° = sin 15°, and sin² 15° = (1 − cos 30°)/2; cos 36° = 1 − 2 sin² 18°.

``check`` compares decimals."""
from math import cos, pi, sin, sqrt

PARAMS = {'deg': 75}
ANSWER = '(1), (2)'
VARIANTS = [{'deg': 15}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(deg=75):
    s = (sqrt(5) - 1) / 4
    return _label(deg % 360 in (75, 285), abs(1 - 2 * s * s - (sqrt(5) + 1) / 4) < 1e-12)


def check(deg=75):
    return _label(abs(cos(deg * pi / 180) * sin(pi / 12) - (2 - sqrt(3)) / 4) < 1e-12,
                  abs(cos(pi / 5) - (sqrt(5) + 1) / 4) < 1e-12)
