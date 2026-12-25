"""ข้อ 22 — tangents of a parabola meet half-way between the two points: (−10 + 1000)/2 = 495.

``p`` and ``q`` are the −10 and 1000. ``check`` writes the tangents out."""
from fractions import Fraction

PARAMS = {'p': -10, 'q': 1000}
ANSWER = 495
VARIANTS = [{'p': 1, 'q': 4}, {'p': -7, 'q': 7}, {'p': 3, 'q': -20}]


def solve(p, q):
    return Fraction(p + q, 2)


def check(p, q):
    f = lambda x: 2017 * x * x - 2560 * x - 743
    line = lambda t: (4034 * t - 2560, f(t) - (4034 * t - 2560) * t)
    (m, b), (n, c) = line(p), line(q)
    return Fraction(c - b, m - n)
