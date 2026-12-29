"""ข้อ 1 — 2 cos² x = 2 − sin x gives sin x = 0 or 1/2: |sin x − cos 2x| is 1 at 0 and π, and 0 at π/6 and 5π/6.

``check`` tests multiples of π/24."""
from math import cos, pi, sin

PARAMS = {'closed': True}                       # 0 ≤ x ≤ π, or 0 < x < π
ANSWER = '3'
VARIANTS = [{'closed': False}]


def solve(closed=True):
    return '3' if closed else 'ไม่มี'


def check(closed=True):
    K = range(0, 25) if closed else range(1, 24)
    X = [k * pi / 24 for k in K]
    v = [round(abs(sin(x) - cos(2 * x)), 9) for x in X if abs(2 * cos(x) ** 2 - (2 - sin(x))) < 1e-9]
    t = (any(0 < a < 1 for a in v), all(a > 1 for a in v), any(a >= 1 for a in v), all(0 < a <= 1 for a in v))
    return ', '.join(str(i) for i, s in enumerate(t, 1) if s) or 'ไม่มี'
