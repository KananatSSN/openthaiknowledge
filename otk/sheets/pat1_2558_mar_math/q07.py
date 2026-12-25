"""ข้อ 7 — A = 126°, so a − b = 2R(sin 126° − sin 18°) = 2R(cos 36° − cos 72°) = R.

The answer is (a − b)/R for the angles B and C in degrees. ``check`` puts the triangle on a unit circle."""
import cmath
import math

PARAMS = {'B': 18, 'C': 36}
ANSWER = 1
VARIANTS = [{'B': 30, 'C': 90}, {'B': 45, 'C': 60}, {'B': 20, 'C': 50}]


def solve(B, C):
    return 2 * (math.sin(math.radians(B + C)) - math.sin(math.radians(B)))


def check(B, C):
    # an inscribed angle is half its arc: arc CA = 2B, arc AB = 2C
    A, Bp, Cp = 1, cmath.exp(2j * math.radians(C)), cmath.exp(-2j * math.radians(B))
    assert abs(math.degrees(abs(cmath.phase((A - Bp) / (Cp - Bp)))) - B) < 1e-9
    return abs(Bp - Cp) - abs(Cp - A)
