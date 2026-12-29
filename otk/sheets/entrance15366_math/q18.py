"""ข้อ 18 — the base is below 1, so sin x sin 2x > cos x cos 2x: cos 3x < 0, x > π/6.

``check`` tests quarter degrees."""
from math import cos, log, pi, sin

PARAMS = {'base': 0.5}
ANSWER = '(30, 45)'                             # degrees
VARIANTS = [{'base': 2}]


def solve(base=0.5):
    return '(30, 45)' if base < 1 else '(0, 30)'


def check(base=0.5):
    good = []
    for k in range(1, 180):
        t = k / 4 * pi / 180

        def lg(v):
            return log(v) / log(base)
        if lg(sin(t)) + lg(sin(2 * t)) < lg(cos(t)) + lg(cos(2 * t)) - 1e-12:
            good.append(k / 4)
    return f'({good[0] - 0.25:g}, {good[-1] + 0.25:g})'
