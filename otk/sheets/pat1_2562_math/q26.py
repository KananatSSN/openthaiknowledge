"""ข้อ 26 — dividing by h and letting h → 0, f′(x) = 6x² + 2x, so f(x) = 2x³ + x² + c with its local minimum c = 4 at x = 0;
f(2) + f(−1/2) = 24 + 4 = 28.

The increment is ph³ + (3px + q)h² + x(3px + 2q)h. ``check`` uses only the increment: from x = 0 it gives f(h) − f(0),
and it confirms the minimum at 0 by small steps."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'low': 4, 'u': 2, 'v': Fraction(-1, 2)}
ANSWER = 28
VARIANTS = [{'low': 0}, {'p': 1, 'q': 3}, {'p': -1, 'q': 2, 'u': 3, 'v': 1}]


def solve(p, q, low, u, v):
    f = lambda x: p * x ** 3 + q * x ** 2 + low          # q > 0 makes x = 0 the minimum
    return f(u) + f(v)


def check(p, q, low, u, v):
    step = lambda x, h: p * h ** 3 + (3 * p * x + q) * h ** 2 + x * (3 * p * x + 2 * q) * h
    tiny = Fraction(1, 1000)
    assert step(0, tiny) > 0 and step(0, -tiny) > 0
    assert step(0, u) + step(u, v - u) == step(0, v)     # the increments fit together
    return 2 * low + step(0, u) + step(0, v)
