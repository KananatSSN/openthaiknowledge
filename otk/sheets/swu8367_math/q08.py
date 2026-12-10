"""ข้อ 8 — the segment joining the midpoints of the legs is the average of the bases: (5 + 10)/2 = 7.5 cm.

The answer is AB. ``check`` builds the trapezoid in coordinates."""

from fractions import Fraction

PARAMS = {'top': 5, 'bottom': 10}
ANSWER = 7.5
VARIANTS = [{'top': 7}, {'bottom': 16}, {'top': 3, 'bottom': 9}]
TOL = 1e-12


def solve(top=5, bottom=10):
    return float(Fraction(top + bottom, 2))


def check(top=5, bottom=10):
    P, Q = (0.0, 0.0), (float(bottom), 0.0)
    R, S = (bottom - 1.0, 4.0), (bottom - 1.0 - top, 4.0)
    A = ((P[0] + S[0]) / 2, 2.0)
    B = ((Q[0] + R[0]) / 2, 2.0)
    return B[0] - A[0]
