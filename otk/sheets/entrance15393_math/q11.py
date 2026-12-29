"""ข้อ 11 — Ellipse (x + 1)²/11 + (y − 2)²/2 = 1 and hyperbola (x − 1)²/7 − (y − 2)²/2 = 1: both have c = 3.

Only the left branch is reached, in 2 points. ``check`` walks round the ellipse and counts crossings."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 24}                              # the constant of the ellipse
ANSWER = '4'
VARIANTS = [{'k': 2}]


def _list(points, a2, c2):
    t = (False, points == 4, abs(a2 - 7) < 1e-9, abs(c2 - 9) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'


def solve(k=24):
    s = 46 - k
    d = sqrt(16 ** 2 - 4 * 36 * (7 * k - 440))  # 36x² − 16x + 7k − 440 = 0 where the curves meet
    n = 2 * sum((x - 1) ** 2 > 7 for x in ((16 + d) / 72, (16 - d) / 72))
    return _list(n, s / 2, s / 2 - s / 11)


def check(k=24):
    s = 46 - k
    a, b = sqrt(s / 2), sqrt(s / 11)

    def g(t):
        x, y = -1 + a * cos(t), 2 + b * sin(t)
        return 2 * x * x - 7 * y * y - 4 * x + 28 * y - 40
    v = [g((j + 0.5) * pi / 2000) for j in range(4001)]
    return _list(sum(p * q < 0 for p, q in zip(v, v[1:])), a * a, a * a - b * b)
