"""ข้อ 7 — The line y = x + 2 meets the axes at (−2, 0) and (0, 2), so the area is 2.

``check`` finds the intercepts from the equation of the line through both points."""
from fractions import Fraction

PARAMS = {'P': (-1, 1), 'Q': (1, 3)}
ANSWER = 2
VARIANTS = [{'P': (-1, 2)}, {'Q': (2, 7)}, {'P': (1, 4), 'Q': (3, 1)}]


def solve(P=(-1, 1), Q=(1, 3)):
    m = Fraction(Q[1] - P[1], Q[0] - P[0])
    c = P[1] - m * P[0]
    return abs(c * c / m) / 2


def check(P=(-1, 1), Q=(1, 3)):
    # ax + by = k with a = y₁ − y₂, b = x₂ − x₁
    a, b = P[1] - Q[1], Q[0] - P[0]
    k = a * P[0] + b * P[1]
    X, Y = (Fraction(k, a), 0), (0, Fraction(k, b))
    return abs(X[0] * Y[1] - X[1] * Y[0]) / 2
