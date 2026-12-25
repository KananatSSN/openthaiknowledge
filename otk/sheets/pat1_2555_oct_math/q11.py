"""ข้อ 11 — taking the circles apart: 6y = −18, y = −3 and x = ±4. The centre is (0, −3), a = 4, c = 2√3, b = 2: x²/16 + (y + 3)²/4 = 1, choice 2.

The first circle is x² + y² = ``R`` and the focus is on x = −√``f``. The answer is (centre y, a², b²). ``check`` finds the points
by bisection and b from the focus distance."""
import math
from fractions import Fraction

PARAMS = {'R': 25, 'f': 12}
ANSWER = (-3, 16, 4)
VARIANTS = [{'f': 7}, {'R': 13, 'f': 5}, {'R': 19, 'f': 3}]


def solve(R, f):
    y = Fraction(7 - R, 6)
    return y, R - y * y, R - y * y - f


def check(R, f):
    r = math.sqrt(R)
    g = lambda y: R + 6 * y - 7                           # the second circle on the first one
    lo, hi = -r, r
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if g(y) < 0 else (lo, y)
    a = math.sqrt(R - y * y)
    # an end of the minor axis is a away from the focus
    lo, hi = 0.0, a
    for _ in range(100):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if math.hypot(b, math.sqrt(f)) < a else (lo, b)
    return y, a * a, b * b
