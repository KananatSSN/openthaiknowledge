"""ข้อ 16 — Four right angles and five pairs.

``check`` compares slopes; p lists the corners."""
from itertools import combinations
from math import atan2, degrees

PARAMS = {'p': [(1, 0), (2, 1), (3, 0), (3, 2), (2, 3), (2, 2), (1, 2), (0, 1)]}
ANSWER = 9
VARIANTS = [{'p': [(1, 0), (2, 1), (3, 0), (3, 2), (2, 2), (1, 2), (0, 1)]}]


def solve(p=[(1, 0), (2, 1), (3, 0), (3, 2), (2, 3), (2, 2), (1, 2), (0, 1)]):
    s = [(c - a, d - b) for (a, b), (c, d) in zip(p, p[1:] + p[:1])]
    right = sum(a * c + b * d == 0 for (a, b), (c, d) in zip(s, s[1:] + s[:1]))
    return right + sum(a * d == b * c for (a, b), (c, d) in combinations(s, 2))


def check(p=[(1, 0), (2, 1), (3, 0), (3, 2), (2, 3), (2, 2), (1, 2), (0, 1)]):
    angle = [round(degrees(atan2(d - b, c - a))) for (a, b), (c, d) in zip(p, p[1:] + p[:1])]
    turns = sum((angle[k] - angle[k - 1]) % 180 == 90 for k in range(len(angle)))
    flat = [x % 180 for x in angle]
    return turns + sum(flat.count(x) * (flat.count(x) - 1) // 2 for x in set(flat))

