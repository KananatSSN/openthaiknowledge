"""ข้อ 8 — for B(t, t² + 1) the slopes of BA and BC are t and t + 2, so t(t + 2) = −1, t = −1; BA = √2, BC = 3√2, area 3.

The parabola is y = ax² + 1 and C is at x = 2/a, the only place that leaves one right angle. ``check`` minimises
BA · BC (it just reaches 0) and takes the area by the shoelace formula."""
from fractions import Fraction

PARAMS = {'a': 1}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'a': 2}, {'a': Fraction(1, 2)}, {'a': 3}]


def solve(a):
    return Fraction(3) / (Fraction(a) ** 2)              # ½ · √2/a · 3√2/a


def check(a):
    a = float(a)
    c = 2 / a
    at = lambda t: (t, a * t * t + 1)
    A, C = at(0), at(c)

    def ratio(t):                                        # BA·BC divided by the horizontal steps −t and c − t
        return 1 + a * t * a * (t + c)
    lo, hi = -5 / a, 0.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if ratio(p) < ratio(q) else (p, hi)
    B = at((lo + hi) / 2)
    dot = (A[0] - B[0]) * (C[0] - B[0]) + (A[1] - B[1]) * (C[1] - B[1])
    assert abs(dot) < 1e-6
    return abs((A[0] - B[0]) * (C[1] - B[1]) - (C[0] - B[0]) * (A[1] - B[1])) / 2
