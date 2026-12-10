"""ข้อ 11 — each shaded piece is read as a triangle with corners at a top corner, 5 units down that side and the middle of the width 10
units down: ½ · 5 · 2.5 = 6.25, two pieces 12.5.

The answer is the shaded area. The pieces are read as straight-edged triangles, as the transcript does. ``check`` uses the shoelace
formula."""

from fractions import Fraction

PARAMS = {'w': 5, 'h': 15, 'a': 5, 'b': 10}
ANSWER = 12.5
VARIANTS = [{'w': 6}, {'a': 6}, {'w': 8, 'a': 4, 'b': 12}]
TOL = 1e-9
NOTE = "The scan's edges look slightly bowed; they are read as straight."


def solve(w=5, h=15, a=5, b=10):
    return float(2 * Fraction(a * w, 4))


def check(w=5, h=15, a=5, b=10):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    left = shoe([(0, h), (0, h - a), (w / 2, h - b)])
    right = shoe([(w, h), (w, h - a), (w / 2, h - b)])
    return left + right
