"""ข้อ 27 — tangents through (½, 2) touch at x = 0 (y = 2, which only touches the half circle) and x = 1: y = −x + 5/2.

``p`` is the ½. The answer is (slope, constant). ``check`` finds the tangent slopes numerically and counts the meeting points."""
import math
from fractions import Fraction

PARAMS = {'p': Fraction(1, 2)}
ANSWER = (-1, Fraction(5, 2))
VARIANTS = [{'p': Fraction(1, 4)}, {'p': Fraction(-1, 2)}, {'p': Fraction(2, 5)}]


def solve(p):
    return -2 * p, 2 + 2 * p * p


def check(p):
    p = float(p)

    def least(m):                                         # of the line minus the parabola
        lo, hi = -20.0, 20.0
        h = lambda x: 2 + m * (x - p) - 2 + x * x / 2
        for _ in range(100):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (a, hi) if h(a) > h(b) else (lo, b)
        return h(lo)
    ms = [-3.0037 + k / 100 for k in range(600)]
    out = []
    for a, b in zip(ms, ms[1:]):
        if least(a) * least(b) < 0:
            for _ in range(50):
                m = (a + b) / 2
                a, b = (m, b) if least(m) * least(a) > 0 else (a, m)
            gap = [math.sqrt(4 - x * x) - 2 - a * (x - p) for x in (-2 + k / 2500 for k in range(10001))]
            if abs(a) > 1e-6 and sum(u * v < 0 for u, v in zip(gap, gap[1:])) == 2:
                out.append((a, 2 - a * p))
    return out[0] if len(out) == 1 else None
