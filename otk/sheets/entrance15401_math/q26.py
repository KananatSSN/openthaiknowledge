"""ข้อ 26 — sin(x + π/4) ≥ −√2/2 fails only for π < x < 3π/2.

``check`` tests every whole degree."""
from math import cos, radians, sin

PARAMS = {'s': 1}                               # sin x + s·cos x
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s == 1 else 'ไม่มี'            # sin x − cos x ≥ −1 fails for 3π/2 < x < 2π


def check(s=1):
    A = [d for d in range(361) if sin(radians(d)) + s * cos(radians(d)) >= -1 - 1e-12]
    t = (lambda d: d <= 180 or d >= 270, lambda d: d <= 180 or 270 <= d <= 315, lambda d: d <= 180 or 270 <= d <= 330, lambda d: d <= 270 or d >= 315)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if A == [d for d in range(361) if f(d)]) or 'ไม่มี'
