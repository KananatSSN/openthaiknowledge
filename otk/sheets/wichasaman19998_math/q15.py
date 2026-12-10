"""ข้อ 15 — tan A = a/b = 1/3, so a = c/√10 and b = 3c/√10; the area ab/2 = 3c²/20 = 15.

The answer is the area from the hypotenuse c and tan A = p/q. ``check`` places C at the origin and B, A on
the axes and uses the shoelace formula."""

import math
from fractions import Fraction

PARAMS = {'c': 10, 'p': 1, 'q': 3}
ANSWER = 15
VARIANTS = [{'q': 2}, {'c': 5, 'p': 3, 'q': 4}, {'c': 4, 'p': 1, 'q': 1}]


def solve(c=10, p=1, q=3):
    return Fraction(c * c * p * q, 2 * (p * p + q * q))


def check(c=10, p=1, q=3):
    A = math.atan2(p, q)
    pts = [(0, 0), (c * math.sin(A), 0), (0, c * math.cos(A))]      # C, B (a = BC), A (b = CA)
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
