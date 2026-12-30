"""ข้อ 25 — 1,536 − 384. The answer is the option number.

``check`` counts the faces between small cubes."""
from itertools import product

PARAMS = {'o': [1152, 1256, 1348, 1470, 1536]}
ANSWER = 1
VARIANTS = [{'o': [1256, 1348, 1470, 1536, 1152]}]


def solve(o=[1152, 1256, 1348, 1470, 1536]):
    return o.index(64 * 6 * 2 * 2 - 6 * 8 * 8) + 1


def check(o=[1152, 1256, 1348, 1470, 1536]):
    cube = set(product(range(4), repeat=3))
    hidden = sum((x + a, y + b, z + c) in cube for x, y, z in cube for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
    return next(k for k, x in enumerate(o, 1) if x == 4 * hidden)

