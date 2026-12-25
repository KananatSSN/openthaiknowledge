"""ข้อ 11 — A′ is 2x² − x − 15 ≤ 0, [−5/2, 3], and B = (−1, 1] ∪ [5, ∞): B ∩ A′ = (−1, 1], inside choice 2 only.

11 is ``e``. The answer lists the choices that hold the whole set. ``check`` samples x."""
import math
from fractions import Fraction

PARAMS = {'e': 11}
ANSWER = (2,)
VARIANTS = [{'e': Fraction(7, 2)}, {'e': 3}, {'e': 40}]
CHOICES = ((-1, 0), (-1, 2), (0, 1), (0, 3))


def solve(e):
    d = 1 - 8 * (7 - 2 * e)
    if d < 0:
        return (1, 2, 3, 4)
    lo, hi = (1 - math.sqrt(d)) / 4, (1 + math.sqrt(d)) / 4
    parts = [(max(lo, -1), min(hi, 1))]
    if hi >= 5:
        parts.append((5, hi))
    return tuple(i for i, (a, b) in enumerate(CHOICES, 1) if all(a <= u and v < b for u, v in parts))


def check(e):
    S = []
    for k in range(-400, 401):
        x = Fraction(k, 20)
        in_a = 2 * x * x + 3 * x + 7 > 2 * (2 * x + e)    # the base ½ turns the sign round
        if x != -1 and (x * x - 6 * x + 5) / (x + 1) >= 0 and not in_a:
            S.append(x)
    return tuple(i for i, (a, b) in enumerate(CHOICES, 1) if all(a <= x < b for x in S))
