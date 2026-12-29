"""ข้อ 19 — 2 cos x (sin x − 1) > 0 means cos x < 0; cos 2x = 1 at 0, π and 2π, so π drops out.

``check`` tests multiples of π/12."""
from math import cos, pi, sin

PARAMS = {'strict': True}                       # sin 2x > 2 cos x, or ≥
ANSWER = '3'
VARIANTS = [{'strict': False}]


def solve(strict=True):
    return '3' if strict else 'ไม่มี'            # with ≥ both π/2 and 3π/2 come in


def check(strict=True):
    s = set()
    for k in range(25):
        x = k * pi / 12
        d = sin(2 * x) - 2 * cos(x)
        if (d > 1e-9 if strict else d > -1e-9) and abs(cos(x) ** 4 - sin(x) ** 4 - 1) > 1e-9:
            s.add(k)
    opts = (set(range(7, 18)), set(range(7, 19)), set(range(7, 18)) - {12}, set(range(7, 19)) - {12})
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == s) or 'ไม่มี'
