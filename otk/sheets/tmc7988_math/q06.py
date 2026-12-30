"""ข้อ 6 — Parallel lines need b² = ac = −8a, so −8a is a square: of the options only a = −2 (b = ±4).

``check`` searches b for every option; c is the −8."""
from math import isqrt

PARAMS = {'c': -8}
ANSWER = -2
VARIANTS = [{'c': 9}]


def solve(c=-8):
    found = [a for a in (-2, -1, 1, 2, 3) if a * c > 0 and isqrt(a * c) ** 2 == a * c]
    return found[0] if len(found) == 1 else tuple(found)


def check(c=-8):
    # the lines are parallel and not the same line
    found = [a for a in (-2, -1, 1, 2, 3) if any(b and a * c == b * b and a * b != c * c for b in range(-50, 51))]
    return found[0] if len(found) == 1 else tuple(found)

