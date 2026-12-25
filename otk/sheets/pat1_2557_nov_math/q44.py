"""ข้อ 44 — g(x + 1) = (x + 1)² − 2, so g(x) = x² − 2, and s = (g²)′ = 2gg′. s(1) = 2(−1)(2) = −4 and g(1) = −1: 4.

g(f(x)) = x² + 2x + c. ``check`` uses the limit with a small h."""
from fractions import Fraction

PARAMS = {'c': -1, 'at': 1}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'at': 2}, {'c': 3}, {'c': 0, 'at': -3}]


def solve(c, at):
    g = at * at + c - 1
    return 4 * at * g * g


def check(c, at):
    g = lambda t: (t - 1) ** 2 + 2 * (t - 1) + c         # g(t) = g(f(t − 1))
    s = lambda h: (g(at + h) ** 2 - g(at) ** 2) / h
    h = Fraction(1, 10 ** 5)
    return float((s(h) + s(-h)) / 2 * g(at))
