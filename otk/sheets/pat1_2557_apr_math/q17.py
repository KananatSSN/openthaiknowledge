"""ข้อ 17 — at 3: −6/5 + b = 9 − 18 + 11 = 2, b = 16/5. At −2: 2 + a = 4/5 + b, a = 2. |2 + 16| = 18.

The last piece is x² − 6x + c. ``check`` compares the one-sided limits numerically."""
from fractions import Fraction

PARAMS = {'c': 11}
ANSWER = 18
TOL = 1e-5
VARIANTS = [{'c': 9}, {'c': 14}, {'c': 1}]


def solve(c):
    b = c - 9 + Fraction(6, 5)
    a = Fraction(4, 5) + b - 2
    return abs(a + 5 * b)


def check(c):
    h = 1e-7
    # each limit is linear in the unknown constant
    b = ((3 + h) ** 2 - 6 * (3 + h) + c) + 0.4 * (3 - h)
    a = (-0.4 * (-2 + h) + b) - 2
    return abs(a + 5 * b)
