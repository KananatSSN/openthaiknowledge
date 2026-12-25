"""ข้อ 33 — y² = 4(x + 1) and y = x: x² − 4x − 4 = 0, whose roots differ by 4√2, so PQ = 8.

The vertex is (−``p``, 0) and the line y = ``m``x. ``check`` finds the points."""
import math
from fractions import Fraction

PARAMS = {'p': 1, 'm': 1}
ANSWER = 8
VARIANTS = [{'p': 2}, {'m': 2}, {'p': 3, 'm': Fraction(1, 2)}]


def solve(p, m):
    return 4 * p * (1 + Fraction(1) / (m * m))            # a chord through the focus: 4p/sin²


def check(p, m):
    # y²/(4p) − p = x = y/m
    a, b, c = 1 / (4 * p), -1 / float(m), -p
    d = math.sqrt(b * b - 4 * a * c)
    y1, y2 = (-b + d) / (2 * a), (-b - d) / (2 * a)
    return math.dist((y1 / m, y1), (y2 / m, y2))
