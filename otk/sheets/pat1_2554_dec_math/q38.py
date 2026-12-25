"""ข้อ 38 — f″ = 0 makes f a line, so the integral is the average (23 + 103)/2 = 63.

``ends`` are f(0) and f(1). ``check`` adds strips under the line."""
from fractions import Fraction

PARAMS = {'ends': (23, 103)}
ANSWER = 63
VARIANTS = [{'ends': (0, 5)}, {'ends': (-4, 10)}, {'ends': (7, 7)}]


def solve(ends):
    return Fraction(sum(ends), 2)


def check(ends):
    slope = ends[1] - ends[0]
    return sum(ends[0] + slope * Fraction(2 * k + 1, 200) for k in range(100)) / 100
