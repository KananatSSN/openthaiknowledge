"""ข้อ 26 — The point lies on the segment, so it is at most √2 away. The answer is the option number.

``check`` searches a fine grid for the least sums; o lists the squares of the options."""
from math import hypot, sqrt

PARAMS = {'o': (2, 3, 4, 8, 12)}
ANSWER = 1
VARIANTS = [{'o': (4, 3, 2, 8, 12)}]


def solve(o=(2, 3, 4, 8, 12)):
    return o.index(1 ** 2 + (2 - 1) ** 2) + 1


def check(o=(2, 3, 4, 8, 12)):
    S = lambda x, y: hypot(x, y - 2) + hypot(x + 1, y - 1)
    pts = [(i / 20, j / 20) for i in range(-60, 41) for j in range(-20, 81)]
    low = min(S(x, y) for x, y in pts)
    far = max(hypot(x, y - 2) for x, y in pts if S(x, y) < low + 1e-9)
    return min(range(5), key=lambda k: abs(sqrt(o[k]) - far)) + 1

