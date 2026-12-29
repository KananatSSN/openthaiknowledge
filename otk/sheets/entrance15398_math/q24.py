"""ข้อ 24 — n triangles with two sides a and the angle 2π/n between them.

``check`` uses the corner coordinates for n = 3 to 9."""
from math import cos, pi, sin, tan

PARAMS = {'inside': True}                       # inscribed, or drawn round the circle
ANSWER = '1'
VARIANTS = [{'inside': False}]


def solve(inside=True):
    return '1' if inside else 'ไม่มี'


def check(inside=True):
    opts = (lambda n: sin(2 * pi / n), lambda n: cos(2 * pi / n), lambda n: 1 / tan(pi / n), lambda n: tan(pi / n))
    ok = {'1', '2', '3', '4'}
    for n in range(3, 10):
        a = 1.7
        r = a if inside else a / cos(pi / n)
        P = [(r * cos(2 * pi * k / n), r * sin(2 * pi * k / n)) for k in range(n + 1)]
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:])) / 2
        for i, o in enumerate(opts, 1):
            if abs(n * a * a * o(n) / 2 - area) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
