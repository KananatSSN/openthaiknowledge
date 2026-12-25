"""ข้อ 5 — the root is x√x + 1, so f(1) − f(0) = 2/5 + 1 = 1.4.

``u`` is the upper end 1. ``check`` uses Simpson's rule with x = t²."""
import math
from fractions import Fraction

PARAMS = {'u': 1}
ANSWER = Fraction(7, 5)
VARIANTS = [{'u': 4}, {'u': 9}, {'u': Fraction(1, 4)}]


def solve(u):
    return 0.4 * float(u) ** 2.5 + float(u)


def check(u):
    g = lambda t: 2 * t * math.sqrt(t ** 6 + 1 + 2 * t ** 3)
    n = 2000
    h = math.sqrt(u) / n
    return h / 3 * sum(g(k * h) * (1 if k in (0, n) else 4 if k % 2 else 2) for k in range(n + 1))
