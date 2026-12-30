"""ข้อ 22 — 11, 11 + √2, 8 + √2, 12 and 9: the second is the longest. The answer is the option number.

``check`` adds the steps; o lists straight and slanted steps."""
from math import hypot

PARAMS = {'o': ((11, 0), (11, 1), (8, 1), (12, 0), (9, 0))}
ANSWER = 2
VARIANTS = [{'o': ((11, 0), (8, 1), (11, 1), (12, 0), (9, 0))}]


def solve(o=((11, 0), (11, 1), (8, 1), (12, 0), (9, 0))):
    best = 0
    for k in range(1, 5):
        (a, b), (c, d) = o[best], o[k]
        # a slanted step is longer than 1 and shorter than 2, so compare 2(b − d)² with (a − c)²
        x, y = c - a, d - b
        if (x >= 0 and y >= 0) or (y > 0 and 2 * y * y > x * x) or (x > 0 and x * x > 2 * y * y):
            best = k
    return best + 1


def check(o=((11, 0), (11, 1), (8, 1), (12, 0), (9, 0))):
    length = [hypot(a, 0) + b * hypot(1, 1) for a, b in o]
    return length.index(max(length)) + 1

