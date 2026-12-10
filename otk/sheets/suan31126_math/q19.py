"""ข้อ 19 — x + x + (x + 30) + (x + 91) = 385 gives x = 66, so the fourth piece is 157 cm = 1.57 m.

The answer is the fourth piece in metres. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'total': 385, 'd3': 30, 'd4': 61}
ANSWER = 1.57
VARIANTS = [{'total': 405}, {'d3': 40}, {'d4': 51}]
TOL = 1e-9


def solve(total=385, d3=30, d4=61):
    x = Fraction(total - 2 * d3 - d4, 4)
    return float((x + d3 + d4) / 100)


def check(total=385, d3=30, d4=61):
    x = next(x / 4 for x in range(1, 10 ** 4) if 4 * (x / 4) + 2 * d3 + d4 == total)
    return (x + d3 + d4) / 100
