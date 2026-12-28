"""ข้อ 80 — DC : AC = 5 : 3, so DE = 6·5/3 = 10.

AD : AC = p : q. ``check`` uses coordinates."""
import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3, 'ab': 6}
ANSWER = 10
VARIANTS = [{'p': 1}, {'ab': 9}, {'p': 5, 'q': 4, 'ab': 8}]


def solve(p=2, q=3, ab=6):
    return Fraction(ab * (p + q), q)


def check(p=2, q=3, ab=6):
    A, B = (-float(q), 2.0), (-float(q) - ab * 0.6, 2.0 - ab * 0.8)     # C at the origin
    k = (p + q) / q
    return math.dist((k * A[0], k * A[1]), (k * B[0], k * B[1]))
