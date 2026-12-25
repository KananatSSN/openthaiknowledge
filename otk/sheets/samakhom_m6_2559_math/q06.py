"""ข้อ 6 — the limit is the derivative of x·f(x) at 2559: f + 2559·f′ = 7677, so f′ = 2.

``c`` is the 2559, ``f`` the value there and ``v`` the limit. ``check`` takes a line for f and finds its slope."""
from fractions import Fraction

PARAMS = {'c': 2559, 'f': 2559, 'v': 7677}
ANSWER = 2
VARIANTS = [{'v': 2559}, {'c': 3, 'f': 5, 'v': 11}, {'c': 7, 'f': 1, 'v': 0}]


def solve(c, f, v):
    return Fraction(v - f, c)


def check(c, f, v):
    def limit(slope):
        g = lambda x: x * (f + slope * (x - c))
        h = Fraction(1, 1000)                             # g is a quadratic: the middle difference is exact
        return ((g(c + h) - g(c)) / h + (g(c - h) - g(c)) / -h) / 2
    return (v - limit(0)) / (limit(1) - limit(0))
