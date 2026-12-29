"""ข้อ 7 — 27 + 64 + 125 = 216 = 6³.

``check`` compares volumes for whole and half radii."""
from fractions import Fraction as F

PARAMS = {'r': (3, 4, 5)}
ANSWER = 6
VARIANTS = [{'r': (1, 6, 8)}]


def solve(r=(3, 4, 5)):
    return round(sum(v ** 3 for v in r) ** (1 / 3), 9)


def check(r=(3, 4, 5)):
    q = [F(k, 2) for k in range(1, 60) if F(4, 3) * F(k, 2) ** 3 == sum(F(4, 3) * v ** 3 for v in r)]
    return q[0] if len(q) == 1 else None
