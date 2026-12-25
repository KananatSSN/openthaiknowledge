"""ข้อ 33 — with s = sin a + cos a: s² + 5s − 1.04 = 0, s = 0.2 and sin a cos a = −0.48: 125·0.2·1.48 − 36 = 1.

0.04 is ``r``. ``check`` finds a by bisection."""
import math
from fractions import Fraction

PARAMS = {'r': Fraction(1, 25)}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'r': 5}, {'r': Fraction(29, 25)}, {'r': 2}]


def solve(r):
    s = (-5 + math.sqrt(29 + 4 * r)) / 2
    p = (s * s - 1) / 2
    return 125 * s * (1 - p) + 75 * p


def check(r):
    lo, hi = -math.pi / 4, math.pi / 4
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 5 * (math.sin(a) + math.cos(a)) + math.sin(2 * a) < r else (lo, a)
    return 125 * (math.sin(lo) ** 3 + math.cos(lo) ** 3) + 75 * math.sin(lo) * math.cos(lo)
