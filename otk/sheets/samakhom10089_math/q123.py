"""ข้อ 123 — A(0, 6) and B(5, −4): the tangents y = 8x + 6 and y = −12x + 56 meet at (5/2, 26), sum 28.5.

``check`` finds the common points by a search; m is the slope of the line, −m."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 28.5
VARIANTS = [{'m': 4}]


def solve(m=2):
    # the points are x = 0 and x = p = (8 + m)/2; the tangents meet at p/2 on y = 8x + 6
    p = (8 + m) / 2
    return p / 2 + 8 * p / 2 + 6


def check(m=2):
    def f(x):
        return -2 * x * x + 8 * x + 6
    xs = [Fraction(k, 4) for k in range(-80, 81) if f(Fraction(k, 4)) == 6 - m * Fraction(k, 4)]
    assert len(xs) == 2
    lines = []
    for x in xs:
        slope = (f(x + 1) - f(x - 1)) / 2
        lines.append((slope, f(x) - slope * x))
    (a, b), (c, d) = lines
    x = (d - b) / (a - c)
    return float(x + a * x + b)
