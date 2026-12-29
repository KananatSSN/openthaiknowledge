"""ข้อ 17 — cos θ and sin θ − 1/2 must have the same sign: (π/6, π/2) and (5π/6, 3π/2).

``check`` tests half degrees against the four options."""
from math import cos, pi, sin

PARAMS = {'half': 0.5}
ANSWER = '4'
VARIANTS = [{'half': -0.5}]
_O = (((0, 60),), ((60, 150),), ((0, 45), (150, 180)), ((30, 90), (135, 270)))


def solve(half=0.5):
    # sin θ = ±1/2 at a and 180 − a; the pieces run from a to 90 and from 180 − a to 270
    a = 30 if half > 0 else -30
    pieces = [(a, 90), (180 - a, 270)] if a > 0 else [(0, 90), (180 - a, 270), (330, 360)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(p <= x and y <= q for p, q in o) for x, y in pieces)) or 'ไม่มี'


def check(half=0.5):
    good = []
    for k in range(0, 721):
        d = k / 2
        t = d * pi / 180
        if abs(sin(t) - half) > 1e-9 and (cos(t) ** 2 - cos(t)) / (sin(t) - half) < -1e-12:
            good.append(d)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(p < d < q for p, q in o) for d in good)) or 'ไม่มี'
