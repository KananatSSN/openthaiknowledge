"""ข้อ 19 — 4/3 on [−2, −1], 4/3 on [−1, 1] and 20/3 on [1, 3]: 28/3.

``low`` and ``high`` are the ends and ``k`` the 1. ``check`` uses Simpson's rule on short pieces."""
import math
from fractions import Fraction

PARAMS = {'low': -2, 'high': 3, 'k': 1}
ANSWER = Fraction(28, 3)
VARIANTS = [{'low': 0, 'high': 2}, {'k': 4, 'high': 5}, {'low': -4, 'high': -1}]


def solve(low, high, k):
    F = lambda x: Fraction(x ** 3, 3) - k * x
    r = math.isqrt(k)
    cuts = [low] + [c for c in (-r, r) if low < c < high] + [high]
    return sum(abs(F(b) - F(a)) for a, b in zip(cuts, cuts[1:]))


def check(low, high, k):
    f = lambda x: abs(x * x - k)
    H = [low + Fraction(j, 2) for j in range(2 * (high - low))]
    return sum((f(x) + 4 * f(x + Fraction(1, 4)) + f(x + Fraction(1, 2))) / 12 for x in H)
