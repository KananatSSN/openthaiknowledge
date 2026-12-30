"""ข้อ 30 — Eight ways.

``check`` tests the orders of the other boxes; s is the first box."""
from itertools import permutations

PARAMS = {'s': 1}
ANSWER = 8
VARIANTS = [{'s': 2}]


def solve(s=1):
    def ways(path):
        if len(path) == 9:
            return 1
        r, c = path[-1]
        return sum(ways([*path, t]) for t in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if 0 <= min(t) and max(t) < 3 and t not in path)


    return ways([divmod(s - 1, 3)])


def check(s=1):
    count = 0
    for t in permutations([x for x in range(1, 10) if x != s]):
        a = s
        for b in t:
            if (b - a not in (3, -3)) and not (b - a in (1, -1) and (a - 1) // 3 == (b - 1) // 3):
                break
            a = b
        else:
            count += 1
    return count
