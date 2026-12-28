"""ข้อ 78 — CE² = CB·CA gives CA = 144/9 = 16, so AB = 7.

``check`` builds a circle with that tangent length and cuts it with a line from C."""
import math
from fractions import Fraction

PARAMS = {'cb': 9, 'ce': 12}
ANSWER = 7
VARIANTS = [{'cb': 8}, {'cb': 4, 'ce': 6}, {'cb': 10, 'ce': 15}]


def solve(cb=9, ce=12):
    return Fraction(ce * ce, cb) - cb


def check(cb=9, ce=12):
    r = 20.0
    d = math.hypot(r, ce)                        # C at the origin, centre at (d, 0)
    lo, hi = 0.0, math.asin(r / d)
    for _ in range(200):                         # turn the line until its near point is cb away
        t = (lo + hi) / 2
        half = math.sqrt(max(r * r - (d * math.sin(t)) ** 2, 0.0))
        lo, hi = (t, hi) if d * math.cos(t) - half < cb else (lo, t)
    return 2 * half
