"""ข้อ 14 — 9.3 half boxes. The answer is the option number.

``check`` counts the kinds of pieces; o lists the points of the lines."""
from math import dist, isqrt

PARAMS = {'o': [((2, 0), (0, 2), (1, 4), (2, 3), (4, 2)), ((0, 1), (2, 1), (4, 2), (2, 4), (0, 3)), ((4, 1), (3, 0), (2, 1), (0, 2), (2, 4)), ((0, 0), (2, 4), (3, 3), (4, 4)), ((0, 2), (2, 1), (3, 2), (3, 4), (2, 3))]}
ANSWER = 2
VARIANTS = [{'o': [((0, 1), (2, 1), (4, 2), (2, 4), (0, 3)), ((4, 1), (3, 0), (2, 1), (0, 2), (2, 4)), ((0, 0), (2, 4), (3, 3), (4, 4)), ((0, 2), (2, 1), (3, 2), (3, 4), (2, 3)), ((2, 0), (0, 2), (1, 4), (2, 3), (4, 2))]}]


def solve(o=[((2, 0), (0, 2), (1, 4), (2, 3), (4, 2)), ((0, 1), (2, 1), (4, 2), (2, 4), (0, 3)), ((4, 1), (3, 0), (2, 1), (0, 2), (2, 4)), ((0, 0), (2, 4), (3, 3), (4, 4)), ((0, 2), (2, 1), (3, 2), (3, 4), (2, 3))]):
    length = [sum(dist(a, b) for a, b in zip(t, t[1:])) for t in o]
    return length.index(max(length)) + 1


def check(o=[((2, 0), (0, 2), (1, 4), (2, 3), (4, 2)), ((0, 1), (2, 1), (4, 2), (2, 4), (0, 3)), ((4, 1), (3, 0), (2, 1), (0, 2), (2, 4)), ((0, 0), (2, 4), (3, 3), (4, 4)), ((0, 2), (2, 1), (3, 2), (3, 4), (2, 3))]):
    best, k = 0, 0
    for n, t in enumerate(o, 1):
        # whole numbers: roots of 1,000,000 times the squares
        total = sum(isqrt(10 ** 12 * ((a - c) ** 2 + (b - d) ** 2)) for (a, b), (c, d) in zip(t, t[1:]))
        if total > best:
            best, k = total, n
    return k

