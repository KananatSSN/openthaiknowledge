"""ข้อ 3 — |a| : |b| = 2 : 3, so they are 8 and 12 with opposite signs: |a + b| = 4.

``check`` solves for b."""
from fractions import Fraction

PARAMS = {'total': 20, 'ratio': (-2, 3)}
ANSWER = 4
VARIANTS = [{'total': 30}, {'ratio': (-1, 4)}, {'ratio': (2, 3)}]


def solve(total=20, ratio=(-2, 3)):
    p, q = ratio
    return Fraction(total * abs(p + q), abs(p) + abs(q))


def check(total=20, ratio=(-2, 3)):
    r = Fraction(*ratio)
    b = total / (1 + abs(r))
    return abs(r * b + b)
