"""ข้อ 13 — The cube roots of i stand at 30°, 150° and 270°; only 270° makes cos(60° − θ) negative, so Re v = cos(3π/2).

The answer is the angle of v in degrees. ``check`` uses complex numbers."""
import cmath
import math

PARAMS = {'u': 60, 'w': 90}
ANSWER = 270
VARIANTS = [{'u': 75}, {'u': 80}, {'w': 60}]


def solve(u=60, w=90):
    fits = [t for t in (w / 3, w / 3 + 120, w / 3 + 240) if 90 < (u - t) % 360 < 270]
    assert len(fits) == 1
    return fits[0]


def check(u=60, w=90):
    base = cmath.rect(1, math.radians(w)) ** (1 / 3)
    roots = [base * cmath.rect(1, 2 * math.pi * k / 3) for k in range(3)]
    v, = [v for v in roots if (cmath.rect(1, math.radians(u)) / v).real < -1e-9]
    return math.degrees(cmath.phase(v)) % 360
