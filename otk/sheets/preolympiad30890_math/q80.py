"""ข้อ 80 — The tangent makes BC ∥ DE, so DE = 2.5·7/2 = 8.75 and 4DE = 35.

``check`` draws the two tangent circles and measures."""
import math
from fractions import Fraction

PARAMS = {'ab': 2, 'bc': Fraction(5, 2), 'bd': 5}
ANSWER = 35
VARIANTS = [{'bd': 4}, {'bc': Fraction(3)}, {'ab': 3, 'bc': Fraction(7, 2), 'bd': 6}]


def solve(ab=2, bc=Fraction(5, 2), bd=5):
    return 4 * bc * Fraction(ab + bd, ab)


def check(ab=2, bc=Fraction(5, 2), bd=5):
    r, big = 2.0, 2.0 * (ab + bd) / ab           # A at the origin, tangent line along the x-axis

    def on(radius, t):                           # second point of the circle on the ray at angle t
        return (2 * radius * math.sin(t) * math.cos(t), 2 * radius * math.sin(t) ** 2)

    tb = math.asin(ab / (2 * r))
    lo, hi = tb, tb + math.pi / 2
    for _ in range(100):
        tc = (lo + hi) / 2
        lo, hi = (tc, hi) if math.dist(on(r, tb), on(r, tc)) < bc else (lo, tc)
    assert math.isclose(math.dist((0, 0), on(big, tb)), ab + bd)
    return 4 * math.dist(on(big, tb), on(big, tc))
