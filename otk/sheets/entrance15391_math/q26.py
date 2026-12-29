"""ข้อ 26 — −cos 2θ · cos 4θ = −(cos 6θ + cos 2θ)/2 = 1 − cos² θ − cos² 3θ.

``check`` compares the four options at several angles."""
from math import cos, sin

PARAMS = {'m': 2}                               # B is written with the angle mθ
ANSWER = '4'
VARIANTS = [{'m': 3}]


def solve(m=2):
    return '4' if {abs(m - 1), m + 1} == {1, 3} else 'ไม่มี'    # 1 − cos²(m − 1)θ − cos²(m + 1)θ


def check(m=2):
    T = (0.2, 0.7, 1.3, 2.4)

    def det(t):
        a, b, c, d = sin(t), cos(t), cos(t), sin(t)
        e, f, g, h = cos(m * t), -sin(m * t), -sin(m * t), cos(m * t)
        return (a * e + b * g) * (c * f + d * h) - (a * f + b * h) * (c * e + d * g)
    ok = [str(i) for i, (u, v) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1)), 1)
          if all(abs(1 + u * cos(t) ** 2 + v * cos(3 * t) ** 2 - det(t)) < 1e-9 for t in T)]
    return ', '.join(ok) or 'ไม่มี'
