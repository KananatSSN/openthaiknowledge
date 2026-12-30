"""ข้อ 24 — Each has the upright line as a side.

``check`` tests all pairs of lines; x lists the feet of the lines, 0 under the top."""
from itertools import combinations

PARAMS = {'x': (-11, -8, -5, 0, 3, 7, 11)}
ANSWER = 6
VARIANTS = [{'x': (-11, -8, -5, 0, 3, 7, 9, 11)}]


def solve(x=(-11, -8, -5, 0, 3, 7, 11)):
    return len(x) - 1


def check(x=(-11, -8, -5, 0, 3, 7, 11)):
    # top at height 24; test the angle at each foot and at the top
    def right(a, b):
        return a * b == 0 or a * b + 24 * 24 == 0
    return sum(right(a, b) for a, b in combinations(x, 2))

