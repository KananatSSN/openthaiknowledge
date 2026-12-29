"""ข้อ 27 — 2(x + y) − 4 = 1, 6 − 2z = 0, 3y + yz = 1: x + y = 5/2, z = 3, y = 1/6 and a = (5/2 + 2)/6.

``check`` searches fractions for the three unknowns."""
from fractions import Fraction as F

PARAMS = {'t': 2}                               # the entry beside x + y
ANSWER = 27 / 36
VARIANTS = [{'t': 1}]


def solve(t=2):
    return (2 * t + 1 / 2) / 6


def check(t=2):
    G = [F(k, 6) for k in range(-60, 61)]
    s = next(s for s in G if 2 * s - 2 * t == 1)
    z = next(z for z in G if 3 * 2 - 2 * z == 0)
    y = next(y for y in G if 3 * y + z * y == 1)
    return float(s * y + t * y)
