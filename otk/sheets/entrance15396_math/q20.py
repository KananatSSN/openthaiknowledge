"""ข้อ 20 — At θ = π/4, cos 2θ = 0 < sin 2θ = 1; statement 3 stops being true after π/8.

``check`` tests the statements on many numbers."""
from math import acos, asin, atan, cos, pi, sin, sqrt, tan

PARAMS = {'top': 4}                             # 0 ≤ θ ≤ π/top
ANSWER = '3'
VARIANTS = [{'top': 8}]


def solve(top=4):
    return '3' if top < 8 else 'ไม่มี'


def check(top=4):
    X = [k / 20 for k in range(-19, 20)]
    A = (0.2, 0.6, 1.1, 1.9, 2.7)
    t = (all(abs(asin(x) - atan(x / sqrt(1 - x * x))) < 1e-9 for x in X),
         all(abs(cos(a) ** 2 / tan(a) - tan(a) * sin(a) ** 2 - 2 / tan(2 * a)) < 1e-9 for a in A),
         all(cos(2 * a) >= sin(2 * a) - 1e-12 for a in (k * pi / top / 100 for k in range(101))),
         all(abs(sin(pi / 2 + 2 * acos(x / 2)) - (x * x / 2 - 1)) < 1e-9 for x in (k / 10 for k in range(-20, 21))))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
