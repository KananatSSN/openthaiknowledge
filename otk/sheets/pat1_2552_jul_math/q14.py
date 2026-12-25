"""ข้อ 14 — PQ is a diameter, so ℓ₂ is parallel to ℓ₁ on the other side of (5, 0): x − 2y − 15 = 0, which holds (15, 0).

``c`` is the constant 5 of ℓ₁; the radius follows from it. The answer lists the points on ℓ₂. ``check`` finds P and Q."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = (4,)
VARIANTS = [{'c': 0}, {'c': 7}, {'c': -15}]
POINTS = ((0, Fraction(5, 2)), (8, -1), (1, -8), (15, 0))


def solve(c):
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if x - 2 * y - 10 - c == 0)


def check(c):
    t = Fraction(-(5 + c), 5)                             # P is the foot of the perpendicular from (5, 0)
    P = (5 + t, -2 * t)
    assert P[0] - 2 * P[1] + c == 0
    Q = (10 - P[0], -P[1])
    # ℓ₂ is perpendicular to PQ at Q
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if (x - Q[0]) * (P[0] - Q[0]) + (y - Q[1]) * (P[1] - Q[1]) == 0)
