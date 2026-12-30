"""ข้อ 9 — A = 7, B = 21, C = 30, E = 14 and D = 28.

``check`` tries whole numbers; m is the 72."""
from fractions import Fraction

PARAMS = {'m': 72}
ANSWER = 28
VARIANTS = [{'m': 60}]


def solve(m=72):
    b = Fraction(3 * (100 - m), 4)
    return 100 - 58 - b * 2 / 3


def check(m=72):
    out = []
    for a in range(100):
        b = 3 * a
        e = 2 * a
        c = 58 - a - b
        d = 100 - a - b - c - e
        if c + d + e == m and min(c, d) >= 0:
            out.append(d)
    return out[0] if len(out) == 1 else None

