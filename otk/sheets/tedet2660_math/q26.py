"""ข้อ 26 — 7 14 2 5, 13 1 11 15, 10 8 3 6 and 4 9 16 12.

``check`` tries all numbers cell by cell; r is the sum 27 of the third row."""
from itertools import permutations

PARAMS = {'r': 27}
ANSWER = 3
VARIANTS = [{'r': 34}]


def solve(r=27):
    left = set(range(1, 17)) - {7, 14, 13, 11, 8, 6}
    found = set()
    for x, c, b2 in permutations(left, 3):
        y, a, d, b4 = 7 - x, r - 14 - c, 14 - c, 16 - b2
        e = 10 - b2
        f, g = 32 - x - 11 - a, 38 - y - b4 - 6
        if sorted((x, y, c, a, d, b2, b4, e, f, g)) == sorted(left):
            found.add(a)
    return found.pop() if len(found) == 1 else None


def check(r=27):
    def go(grid, left):
        if len(grid) == 16:
            return {grid[10]} if [sum(grid[c::4]) for c in range(4)] == [34, 32, 32, 38] else set()
        k = len(grid)
        fixed = {0: 7, 1: 14, 4: 13, 6: 11, 9: 8, 11: 6}
        out = set()
        for v in ([fixed[k]] if k in fixed else sorted(left)):
            new = grid + [v]
            if k % 4 == 3 and sum(new[-4:]) != (28, 40, r, 136 - 68 - r)[k // 4]:
                continue
            if sum(new[k % 4::4]) > (34, 32, 32, 38)[k % 4]:
                continue
            out |= go(new, left - {v})
        return out
    found = go([], frozenset(set(range(1, 17)) - {7, 14, 13, 11, 8, 6}))
    return found.pop() if len(found) == 1 else None

