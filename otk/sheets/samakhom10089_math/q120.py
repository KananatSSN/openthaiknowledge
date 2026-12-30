"""ข้อ 120 — 3 double rooms for the pair, C(7, 2)C(5, 2) = 210 for the other two, 3! for the single rooms: 3780.

``check`` fills the rooms one by one; the parameters are the numbers of double and single rooms."""
from itertools import combinations
from math import factorial

PARAMS = {'double': 3, 'single': 3}
ANSWER = 3780
VARIANTS = [{'double': 2, 'single': 3}]


def solve(double=3, single=3):
    n = 2 * double + single - 2
    return double * factorial(n) // 2 ** (double - 1)


def check(double=3, single=3):
    def fill(people, rooms):
        if not rooms:
            return 1
        total = 0
        for c in combinations(people, rooms[0]):
            if len({0, 1} & set(c)) == 1:
                continue       # 0 and 1 must be together
            total += fill([p for p in people if p not in c], rooms[1:])
        return total
    return fill(list(range(2 * double + single)), [2] * double + [1] * single)
