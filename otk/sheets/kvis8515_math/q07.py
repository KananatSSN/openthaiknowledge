"""ข้อ I.7 — 5x + 3y = 3 and ax − by = 2 meet in at least two points only if they are the same line: (a, −b) = (2/3)(5, 3), so a = 10/3,
b = −2 and a + b = 4/3.

The answer is a + b. ``solve`` scales the first equation; ``check`` puts two points of the first line into the second and solves for a, b.
"""

from fractions import Fraction

PARAMS = {"line": (5, 3, 3), "rhs": 2}
ANSWER = 4 / 3
VARIANTS = [{"line": (2, 1, 4)}, {"rhs": 6}, {"line": (1, -2, 5), "rhs": -1}]
TOL = 1e-12


def solve(line=(5, 3, 3), rhs=2):
    p, q, r = line
    k = Fraction(rhs, r)
    return float(k * p - k * q)


def check(line=(5, 3, 3), rhs=2):
    p, q, r = (Fraction(v) for v in line)
    pts = [(x, (r - p * x) / q) for x in (Fraction(0), Fraction(1))] if q else [((r - q * y) / p, y) for y in (Fraction(0), Fraction(1))]
    (x1, y1), (x2, y2) = pts
    det = x1 * (-y2) - x2 * (-y1)
    a = (rhs * (-y2) - rhs * (-y1)) / det
    b = (x1 * rhs - x2 * rhs) / det
    return float(a + b)
