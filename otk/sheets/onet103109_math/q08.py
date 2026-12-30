"""ข้อ 8 — ADE is 2/5 and DCF 1/4 of the rectangle: 20 − 8 − 5 = 7.

``check`` uses the formula with coordinates; k is the 4 in AE = 4EB."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 7
TOL = 1e-09
VARIANTS = [{'k': 3}]


def solve(k=4):
    return 20 - 10 * k / (k + 1) - 5


def check(k=4):
    e = Fraction(5 * k, k + 1)                              # AB = 5, BC = 4, D = (0, 0)
    pts = [(5, 4), (5, 2), (0, 0), (e, 4)]
    return float(abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2)

