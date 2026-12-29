"""ข้อ 30 — The tangent falls at 3, is level at 2, rises gently at 5 and steeply at 0, so the number is 3250.

``slopes`` are rough values at 0, 2, 3, 5 read from the drawing; only their order matters.
``check`` tries every order."""
from itertools import permutations

PARAMS = {'slopes': (2.5, 0, -1.2, 0.4)}
ANSWER = 3250
VARIANTS = [{'slopes': (0.3, 0, -1.2, 0.4)}, {'slopes': (-1, 0, 2, 3)}, {'slopes': (1, -2, 0, -1)}]


def solve(slopes=(2.5, 0, -1.2, 0.4)):
    a, b, c, d = (x for _, x in sorted(zip(slopes, (0, 2, 3, 5))))
    return 1000 * a + 100 * b + 10 * c + d


def check(slopes=(2.5, 0, -1.2, 0.4)):
    at = dict(zip((0, 2, 3, 5), slopes))
    a, b, c, d = next(p for p in permutations(at) if at[p[0]] < at[p[1]] < at[p[2]] < at[p[3]])
    return 1000 * a + 100 * b + 10 * c + d
