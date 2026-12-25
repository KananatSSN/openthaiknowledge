"""ข้อ 1 — the hyperbola has c² = (144 + 81)/25 = 9, so a² = 7 + 9 = 16.

``A``, ``B`` and ``k`` are the 144, 81 and 25, ``b2`` the 7. ``check`` finds the focus and then a from sums and differences of distances."""
import math
from fractions import Fraction

PARAMS = {'A': 144, 'B': 81, 'k': 25, 'b2': 7}
ANSWER = 16
VARIANTS = [{'b2': 16}, {'k': 9}, {'A': 16, 'B': 9, 'k': 1}]


def solve(A, B, k, b2):
    return b2 + Fraction(A + B, k)


def check(A, B, k, b2):
    a = math.sqrt(A / k)
    P = (2 * a, math.sqrt(3 * B / k))                     # on the hyperbola
    gap = lambda c: math.hypot(P[0] + c, P[1]) - math.hypot(P[0] - c, P[1])
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if gap(c) < 2 * a else (lo, c)
    return math.hypot(lo, math.sqrt(b2)) ** 2             # from the end of the short axis to a focus is a
