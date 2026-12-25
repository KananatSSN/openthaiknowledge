"""ข้อ 32 — the two equations give cos B = 4/5 and cos C = 5/13. b = 20·(3/5)/(12/13) = 13 and a = 13·5/13 + 20·4/5 = 21: 54.

The right sides are ``p`` and ``s`` (cos B + cos C = s) and AB = ``c``. ``check`` finds B by bisection and builds the
triangle."""
import math
from fractions import Fraction

PARAMS = {'p': 15, 's': Fraction(77, 65), 'c': 20}
ANSWER = 54
VARIANTS = [{'c': 50}, {'p': Fraction(23, 5), 's': Fraction(7, 5), 'c': 9}, {'p': 6, 's': 1, 'c': 10}]


def solve(p, s, c):
    cb = (p + 13 * s) / Fraction(38)
    cc = s - cb
    b = c * math.sqrt((1 - cb * cb) / (1 - cc * cc))
    return b * cc + c * cb + b + c


def check(p, s, c):
    lo, hi = 0.0, math.pi / 2
    for _ in range(100):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if 25 * math.cos(B) - 13 * (s - math.cos(B)) > p else (lo, B)
    C = math.acos(s - math.cos(lo))
    # B = (0, 0), A at distance c in direction B, C on the x axis
    ax, ay = c * math.cos(lo), c * math.sin(lo)
    a = ax + ay / math.tan(C)
    return a + c + math.hypot(a - ax, ay)
