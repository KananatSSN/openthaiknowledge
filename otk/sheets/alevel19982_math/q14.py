"""ข้อ 14 — The sum is 2|z|² + 2, so A is the open disc |z| < 1, and ก, ข and ค all hold.

``bound`` is the 4 of the paper; squaring keeps a point inside only when the radius is at most 1.
``check`` samples points of A."""
import cmath
import math

PARAMS = {'bound': 4}
ANSWER = 'ก, ข, ค'
VARIANTS = [{'bound': 3}, {'bound': 6}, {'bound': 10}]


def solve(bound=4):
    radius2 = (bound - 2) / 2
    return 'ก, ข, ค' if radius2 <= 1 else 'ก, ข'


def check(bound=4):
    def inside(z):
        return abs(z - 1j) ** 2 + abs(z + 1j) ** 2 < bound
    points = [cmath.rect(r / 100, math.radians(t)) for r in range(0, 300) for t in range(0, 360, 15)]
    A = [z for z in points if abs(z - 1j) ** 2 + abs(z + 1j) ** 2 < bound - 1e-9]    # off the edge
    tests = (('ก', lambda z: complex(z.real, 0)), ('ข', lambda z: z.conjugate()), ('ค', lambda z: z * z))
    return ', '.join(k for k, f in tests if all(inside(f(z)) for z in A))
