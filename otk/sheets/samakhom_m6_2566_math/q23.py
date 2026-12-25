"""ข้อ 23 — w = z/(z − 1), so |z − w|² = |z − 2|²/|z − 1|² = (5 − 4c)/(2 − 2c) = 5/2 with c = Re z: c = 0 and z = ±i.

``v`` is the 5/2. The answer lists (Re z, Im z, Re w, Im w), Im z > 0 first. ``check`` turns z round the circle."""
import cmath
import math
from fractions import Fraction

PARAMS = {'v': Fraction(5, 2)}
ANSWER = ((0, 1, Fraction(1, 2), Fraction(-1, 2)), (0, -1, Fraction(1, 2), Fraction(1, 2)))
VARIANTS = [{'v': 3}, {'v': Fraction(7, 3)}, {'v': 10}]


def solve(v):
    c = Fraction(2 * v - 5) / (2 * v - 4)
    s = math.sqrt(1 - c * c)
    # w = z/(z − 1) has the real part ½ and the imaginary part −s/(2 − 2c)
    return (c, s, Fraction(1, 2), -s / (2 - 2 * c)), (c, -s, Fraction(1, 2), s / (2 - 2 * c))


def check(v):
    w = lambda z: z / (z - 1)
    lo, hi = 1e-6, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        z = cmath.exp(1j * t)
        lo, hi = (t, hi) if abs(z - w(z)) ** 2 > v else (lo, t)
    out = []
    for t in (lo, -lo):
        z = cmath.exp(1j * t)
        assert abs(z + w(z) - z * w(z)) < 1e-9
        out.append((z.real, z.imag, w(z).real, w(z).imag))
    return tuple(out)
