"""ข้อ 23 — the limit is f′(0), the slope of the tangent 2y = 3x + 2: 3/2.

Tangent py = qx + r at x0 (f(x0) is read from the line). ``check`` builds f = tangent line + (x − x0)² and takes the
difference quotient at a tiny h."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3, 'r': 2, 'x0': 0}
ANSWER = Fraction(3, 2)
TOL = 1e-6
VARIANTS = [{'p': 1, 'q': -2, 'r': 5, 'x0': 1}, {'p': 3, 'q': 1, 'r': 0, 'x0': 2}, {'p': 4, 'q': -6, 'r': 1}]


def solve(p=2, q=3, r=2, x0=0):
    return Fraction(q, p)


def check(p=2, q=3, r=2, x0=0):
    line = lambda x: (q * x + r) / p
    f = lambda x: line(x) + (x - x0) ** 2
    y0 = line(x0)
    h = 1e-7
    return (f(x0 + h) - y0) / h
