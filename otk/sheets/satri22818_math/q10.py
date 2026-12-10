"""ข้อ 10 — midpoints twice halve the square: IJKL has side 8 (area 64) and its inscribed circle radius 4: 64 − 3.14·16 = 13.76.

The answer is the shaded area with π = 3.14. ``check`` builds the midpoints and measures IJKL's side."""

from fractions import Fraction

PARAMS = {'s': 16}
ANSWER = 13.76
VARIANTS = [{'s': 8}, {'s': 20}, {'s': 10}]
TOL = 1e-9


def solve(s=16):
    t = Fraction(s, 2)
    return float(t * t - Fraction(314, 100) * (t / 2) ** 2)


def check(s=16):
    import math
    sq = [(0.0, 0.0), (s, 0.0), (s, s), (0.0, s)]
    mid = lambda P: [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(P, P[1:] + P[:1])]
    inner = mid(mid(sq))
    side = math.dist(inner[0], inner[1])
    return round(side * side - 3.14 * (side / 2) ** 2, 9)
