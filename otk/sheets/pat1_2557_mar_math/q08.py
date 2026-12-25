"""ข้อ 8 — C₂ is C₁ reflected in L, so its centre is twice the foot of the perpendicular from (0, 0): (2ab², 2a²b)/(a² + b²), and
r² = a²b²/(a² + b²). That gives (a² + b²)(x² + y²) − 4ab(bx + ay) + 3a²b² = 0.

The stem keeps a and b general; the solver takes a = 3, b = 4 and returns (D, E, F) of x² + y² + Dx + Ey + F = 0, which is
choice 2 divided by a² + b². ``check`` finds the foot by search along L."""
from fractions import Fraction

PARAMS = {'a': 3, 'b': 4}
ANSWER = (Fraction(-192, 25), Fraction(-144, 25), Fraction(432, 25))
TOL = 1e-6
VARIANTS = [{'a': 1, 'b': 1}, {'a': 2, 'b': 5}, {'a': 6}]


def solve(a, b):
    n = a * a + b * b
    return Fraction(-4 * a * b * b, n), Fraction(-4 * a * a * b, n), Fraction(3 * a * a * b * b, n)


def check(a, b):
    point = lambda t: (a * t, b * (1 - t))
    size = lambda t: sum(v * v for v in point(t))
    lo, hi = -5.0, 5.0
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if size(p) < size(q) else (p, hi)
    x, y = point((lo + hi) / 2)
    r2 = x * x + y * y
    cx, cy = 2 * x, 2 * y
    return -2 * cx, -2 * cy, cx * cx + cy * cy - r2
