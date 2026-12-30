"""ข้อ 15 — P(x) = 2x² + 3x + c with P(1) = 10 gives c = 5, so P(−1/2) = 1/2 − 3/2 + 5 = 4.

``check`` puts a polynomial through P(1), P(2), P(3), …; p1 is the 10."""
from fractions import Fraction

PARAMS = {'p1': 10}
ANSWER = 4
VARIANTS = [{'p1': 12}]


def solve(p1=10):
    return Fraction(1, 2) - Fraction(3, 2) + (p1 - 5)


def check(p1=10):
    y = [Fraction(p1)]
    for x in range(1, 5):
        y.append(y[-1] + 4 * x + 5)
    x, total = Fraction(-1, 2), Fraction(0)                 # Lagrange
    for i in range(5):
        term = y[i]
        for j in range(5):
            if i != j:
                term *= (x - j - 1) / (i - j)
        total += term
    return total

