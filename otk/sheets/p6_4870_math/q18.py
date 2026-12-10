"""ข้อ 18 — a semicircle of diameter 14 has the arc (22/7)·7 = 22 plus the diameter 14: 36 in (option 4).

The answer is the perimeter. ``check`` sums small chords along the arc."""

from fractions import Fraction

PARAMS = {'d': 14, 'pi': '22/7'}
ANSWER = 36
VARIANTS = [{'d': 28}, {'d': 7}, {'d': 42}]
TOL = 1e-6


def solve(d=14, pi='22/7'):
    v = Fraction(pi) * d / 2 + d
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, pi='22/7'):
    import math
    r = d / 2
    N = 100000
    pts = [(r * math.cos(math.pi * i / N), r * math.sin(math.pi * i / N)) for i in range(N + 1)]
    arc = sum(math.dist(pts[i], pts[i + 1]) for i in range(N))
    return arc * float(Fraction(pi)) / math.pi + d
