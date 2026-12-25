"""ข้อ 13 — squaring and adding: 4 + 9 + 12 sin(A + B) = 17, so sin C = sin(A + B) = 1/3.

``s`` and ``t`` are the 4 and 1. ``check`` finds A by bisection and B from its sine and cosine."""
import math
from fractions import Fraction

PARAMS = {'s': 4, 't': 1}
ANSWER = Fraction(1, 3)
VARIANTS = [{'t': 0}, {'s': 3, 't': 3}, {'t': 2}]


def solve(s, t):
    return Fraction(s * s + t * t - 13, 12)


def check(s, t):
    cos_b = lambda a: (s - 2 * math.sin(a)) / 3
    sin_b = lambda a: (t - 2 * math.cos(a)) / 3
    g = lambda a: cos_b(a) ** 2 + sin_b(a) ** 2 - 1
    lo = math.atan2(s, t)                                 # g is least here and largest half a turn on
    hi = lo + math.pi
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if g(a) < 0 else (lo, a)
    return math.sin(lo + math.atan2(sin_b(lo), cos_b(lo)))
