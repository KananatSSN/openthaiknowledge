"""ข้อ 17 — arc 2 on the unit circle puts B at angle 2, so 2ab = sin 4; 4 lies in [π/2, 3π/2], where arcsin(sin θ) = π − θ: π − 4.

The answer is arcsin(2ab). ``check`` uses the math library on the coordinates."""

PARAMS = {'arc': 2.0}
ANSWER = 3.141592653589793 - 4
VARIANTS = [{'arc': 0.5}, {'arc': 1.0}, {'arc': 2.5}]
TOL = 1e-12


def solve(arc=2.0):
    import math
    t = 2 * arc
    while t > 3 * math.pi / 2:
        t -= 2 * math.pi
    return math.pi - t if t > math.pi / 2 else t


def check(arc=2.0):
    import math
    a, b = math.cos(arc), math.sin(arc)
    return math.asin(2 * a * b)
