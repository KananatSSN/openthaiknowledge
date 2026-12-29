"""ข้อ 15 — x + y runs from 3π/2 to 2π, and y ≤ π is the tighter bound above.

``check`` tests a grid of 15° steps."""
from math import cos, pi, sin

PARAMS = {'cos_sign': 1}
ANSWER = '2'
VARIANTS = [{'cos_sign': -1}]


def solve(cos_sign=1):
    return '2' if cos_sign > 0 else 'ไม่มี'     # then x + y runs from π to 3π/2


def check(cos_sign=1):
    v = range(-60, 435, 15)
    A = {(x, y) for x in v for y in v if 0 < x <= 180 and 0 < y <= 180
         and cos_sign * cos((x + y) * pi / 180) > -1e-9 and sin((x + y) * pi / 180) < 1e-9}
    said = (lambda x, y: 270 - x <= y <= 360 - x and x <= 180, lambda x, y: 270 - x <= y <= 180 and x <= 180,
            lambda x, y: 0 < y <= 360 - x and x > 0, lambda x, y: 135 <= x <= 180 and 135 <= y <= 180)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {(x, y) for x in v for y in v if s(x, y)} == A) or 'ไม่มี'
