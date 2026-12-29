"""ข้อ 22 — v × w = (b + 3a, −6 − 2b, 2a − 2), so a = 4, b = −8 and a − 2b = 20.

``check`` searches whole a and b."""
from fractions import Fraction

PARAMS = {'cross': (4, 10, 6)}
ANSWER = 20
VARIANTS = [{'cross': (3, -6, 0)}, {'cross': (7, -8, 2)}, {'cross': (-1, -10, -4)}]


def solve(cross=(4, 10, 6)):
    a, b = Fraction(cross[2] + 2, 2), Fraction(-6 - cross[1], 2)
    assert b + 3 * a == cross[0]
    return a - 2 * b


def check(cross=(4, 10, 6)):
    v = (2, 1, -3)
    for a in range(-30, 31):
        for b in range(-30, 31):
            w = (2, a, b)
            if tuple(v[i - 2] * w[i - 1] - v[i - 1] * w[i - 2] for i in range(3)) == cross:
                return a - 2 * b
