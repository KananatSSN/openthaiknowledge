"""ข้อ 2 — 2t/(1 + t²) + 2t/(1 − t²) = 4t/(1 − t⁴).

``check`` puts angles in."""
from math import cos, sin, sqrt, tan

PARAMS = {'s': 1}                               # sin A + s·tan A
ANSWER = '1'
VARIANTS = [{'s': 0}]


def solve(s=1):
    return '1' if s else 'ไม่มี'                 # sin A alone is 2t/(1 + t²)


def check(s=1):
    ok = {'1', '2', '3', '4', '5'}
    for a in (0.4, 1.1, 2.3):
        t, v = tan(a / 2), sin(a) + s * sin(a) / cos(a)
        for i, o in enumerate((4 * t / (1 - t ** 4), 4 * t / (1 - t * t), 4 * t / (1 + t * t), 4 * t * t / sqrt(1 + t * t), 2 * t / sqrt(1 + t * t) + 2 * t), 1):
            if abs(o - v) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
