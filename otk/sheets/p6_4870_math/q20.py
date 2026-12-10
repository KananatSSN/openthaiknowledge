"""ข้อ 20 — once round a radius-21 pool is 2·(22/7)·21 = 132 m (option 2).

The answer is the circumference. ``check`` sums small chords."""

from fractions import Fraction

PARAMS = {'r': 21, 'pi': '22/7'}
ANSWER = 132
VARIANTS = [{'r': 14}, {'r': 7}, {'r': 35}]
TOL = 1e-6


def solve(r=21, pi='22/7'):
    v = 2 * Fraction(pi) * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=21, pi='22/7'):
    import math
    N = 100000
    pts = [(r * math.cos(2 * math.pi * i / N), r * math.sin(2 * math.pi * i / N)) for i in range(N + 1)]
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(N)) * float(Fraction(pi)) / math.pi
