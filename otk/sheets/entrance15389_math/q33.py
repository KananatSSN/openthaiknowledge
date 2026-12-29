"""ข้อ 33 — the best corner is (4, 0), on x − 2y = 4.

As printed z grows by 1 for each step (2, 1) along that edge, so it has no greatest value; the key
takes the best corner. ``check`` finds the corners as crossings of the border lines."""
from fractions import Fraction as F
from itertools import combinations

PARAMS = {'z': (3, -5)}
ANSWER = '2'
VARIANTS = [{'z': (3, -7)}, {'z': (-1, -5)}]


def _pick(p):
    x, y = p
    truth = (F(x) / 3 + F(y) / 2 == 1, F(x) / 4 - F(y) / 2 == 1, x == 3, y == 4)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)


def solve(z=(3, -5)):
    return _pick(max(((0, 2), (3, 0), (4, 0)), key=lambda p: z[0] * p[0] + z[1] * p[1]))


def check(z=(3, -5)):
    lines = ((1, -2, 4), (2, 3, 6), (1, 0, 0), (0, 1, 0))
    corners = []
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        t = a * e - b * d
        if t:
            x, y = F(c * e - b * f, t), F(a * f - c * d, t)
            if x - 2 * y <= 4 and 2 * x + 3 * y >= 6 and x >= 0 and y >= 0:
                corners.append((x, y))
    return _pick(max(corners, key=lambda p: z[0] * p[0] + z[1] * p[1]))
