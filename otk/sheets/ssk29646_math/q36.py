"""ข้อ 2.1 — 2(x + 4) + 7 > 5(x − 9) gives x < 20 (a ≤ 19); 1.4 ≤ (6 − x)/7 ≤ 4.9 gives −28.3 ≤ x ≤ −3.8 (b ≥ −28): a − b ≤ 47.

The answer is the largest a − b. ``check`` tests integers."""

from fractions import Fraction

PARAMS = {'lo': (14, 10), 'hi': (49, 10)}
ANSWER = 47
VARIANTS = [{'lo': (7, 10)}, {'hi': (21, 10)}, {'lo': (2, 1), 'hi': (3, 1)}]


def solve(lo=(14, 10), hi=(49, 10)):
    import math
    a = 19
    bmin = math.ceil(6 - 7 * Fraction(*hi))
    return a - bmin


def check(lo=(14, 10), hi=(49, 10)):
    A = [x for x in range(-200, 200) if 2 * (x + 4) + 7 > 5 * (x - 9)]
    B = [x for x in range(-200, 200) if Fraction(*lo) <= Fraction(6 - x, 7) <= Fraction(*hi)]
    return max(A) - min(B)
