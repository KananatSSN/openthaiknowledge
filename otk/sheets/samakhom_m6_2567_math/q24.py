"""ข้อ 24 — the angles are 120°, and with O as the origin 225 − 30a·Z = 25 − 10b·Z = 36 − 12c·Z = 60: a·Z, b·Z, c·Z are 5.5, −3.5, −2.

Then OZ² = (2/3)(5.5² + 3.5² + 2²) = 31. ``sides`` holds OA, OB and OC. ``check`` crosses two perpendicular bisectors."""
import math
from fractions import Fraction

PARAMS = {'sides': (15, 5, 6)}
ANSWER = 31
VARIANTS = [{'sides': (3, 4, 5)}, {'sides': (2, 2, 7)}, {'sides': (1, 6, 10)}]


def solve(sides):
    # the three unit vectors add to 0, which fixes the common value
    k = Fraction(sum(sides)) / sum(Fraction(1, s) for s in sides)
    return Fraction(2, 3) * sum(((s * s - k) / (2 * s)) ** 2 for s in sides)


def check(sides):
    A, B, C = [(s * math.cos(t), s * math.sin(t)) for s, t in zip(sides, (0.3, 0.3 + 2 * math.pi / 3, 0.3 + 4 * math.pi / 3))]
    a, b, e = B[0] - A[0], B[1] - A[1], (math.hypot(*B) ** 2 - math.hypot(*A) ** 2) / 2
    c, d, f = C[0] - A[0], C[1] - A[1], (math.hypot(*C) ** 2 - math.hypot(*A) ** 2) / 2
    det = a * d - b * c
    return ((e * d - b * f) / det) ** 2 + ((a * f - e * c) / det) ** 2
