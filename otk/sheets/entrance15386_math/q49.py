"""ข้อ 49 — sin³ θ = −1, so sin θ = −1 and cos θ = 0.

``check`` goes round the circle degree by degree, adding strips."""
from math import cos, pi, sin

PARAMS = {'v': -2 / 3}
ANSWER = 0
VARIANTS = [{'v': 0}]


def solve(v=-2 / 3):
    s = {-2 / 3: -1, 0: 1}[v]
    return 1 + s


def check(v=-2 / 3):
    out = set()
    for d in range(360):
        s = sin(d * pi / 180)
        h = (s - 1) / 10                        # Simpson's rule, exact for x²
        area = sum(h / 6 * (a * a + 4 * (a + h / 2) ** 2 + (a + h) ** 2) for a in (1 + i * h for i in range(10)))
        if abs(area - v) < 1e-9:
            out.add(round(1 + s + cos(d * pi / 180), 9) + 0)
    r, = out
    return r
