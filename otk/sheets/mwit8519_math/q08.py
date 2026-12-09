"""ข้อ 8 — parallelogram with A, B on top and C, D below (named round as A, B, D, C in the picture), AF : FC = DE : EB = 1 : 2 on the two
sides, O the midpoint of AB, H = CO ∩ FE: the quadrilateral with corners O, H, E, B has 29/84 of the area (for every parallelogram), so
b − a = 55.

The answer is b − a. ``solve`` uses the unit square in exact arithmetic; ``check`` uses a slanted parallelogram in floating point.
"""

from fractions import Fraction

PARAMS = {"p": 1, "q": 2}
ANSWER = 55
VARIANTS = [{"p": 1, "q": 1}, {"p": 2, "q": 1}, {"p": 1, "q": 3}]
NOTE = "The corners are taken in the order O, H, E, B (a simple quadrilateral); the transcriber's coordinates give 29/84 this way."


def _ratio(A, B, C, D, p, q):
    F = tuple(A[i] + (C[i] - A[i]) * p / (p + q) for i in range(2))
    E = tuple(D[i] + (B[i] - D[i]) * p / (p + q) for i in range(2))
    Om = tuple((A[i] + B[i]) / 2 for i in range(2))
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = C, Om, F, E
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    H = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

    def area(P):
        return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2

    return area([Om, H, E, B]) / area([A, B, D, C])


def solve(p=1, q=2):
    one, zero = Fraction(1), Fraction(0)
    r = _ratio((zero, one), (one, one), (zero, zero), (one, zero), Fraction(p), Fraction(q))
    return r.denominator - r.numerator


def check(p=1, q=2):
    r = Fraction(_ratio((0.7, 2.0), (3.7, 2.0), (0.0, 0.0), (3.0, 0.0), p, q)).limit_denominator(10000)
    return r.denominator - r.numerator
