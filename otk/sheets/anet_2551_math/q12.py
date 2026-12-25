"""ข้อ 12 — a = 3, b = 2 and c² = 5. With X² + Y² = 5: X² = 9/5 and Y² = 16/5, so the area is 4XY = 48/5.

``a`` and ``b`` are the half axes, with c > b. ``check`` finds P on the ellipse by bisection."""
import math
from fractions import Fraction

PARAMS = {'a': 3, 'b': 2}
ANSWER = Fraction(48, 5)
VARIANTS = [{'a': 5, 'b': 3}, {'a': 4, 'b': 1}, {'a': 10, 'b': 6}]


def solve(a, b):
    c2 = a * a - b * b
    return 4 * a * b * b * math.sqrt(c2 - b * b) / c2


def check(a, b):
    r = math.sqrt(a * a - b * b)
    lo, hi = 0.0, math.pi / 2
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(a * math.cos(t), b * math.sin(t)) > r else (lo, t)
    return 2 * a * math.cos(lo) * 2 * b * math.sin(lo)
