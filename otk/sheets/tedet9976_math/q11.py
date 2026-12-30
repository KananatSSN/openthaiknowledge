"""ข้อ 11 — Half of 3/4. The answer is the option number.

``check`` computes the area from the corners; o is in thousandths."""
from fractions import Fraction

PARAMS = {'o': [125, 250, 325, 375, 400]}
ANSWER = 4
VARIANTS = [{'o': [250, 325, 375, 400, 125]}]


def solve(o=[125, 250, 325, 375, 400]):
    return o.index(1000 * (1 - 2 * Fraction(1, 8)) / 2) + 1


def check(o=[125, 250, 325, 375, 400]):
    # half of the hexagon above the line from bottom left to top right
    p = [(0, 1), (0.5, 1), (0.75, 0.75), (0.25, 0.25), (0, 0.5)]
    area = abs(sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1]))) / 2
    return next(k for k, x in enumerate(o, 1) if abs(x / 1000 - area) < 1e-9)

