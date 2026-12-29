"""ข้อ 37 — 13·C(4, 2)·48/C(52, 3) = 3744/22100 = 72/425.

``check`` lists the draws by colour."""
from itertools import combinations
from math import comb

PARAMS = {'c': 13}
ANSWER = 72 / 425
VARIANTS = [{'c': 5}]


def solve(c=13):
    return c * 6 * (4 * c - 4) / comb(4 * c, 3)


def check(c=13):
    v = [len({a // 4, b // 4, d // 4}) == 2 for a, b, d in combinations(range(4 * c), 3)]
    return sum(v) / len(v)
