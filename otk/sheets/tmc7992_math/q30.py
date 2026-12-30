"""ข้อ 30 — Each box is emptied by a sum of some of the 6 amounts, and 1, 2, 4, …, 32 reach every number up to 63 and no more: N = 63.

``check`` searches the best amounts for a small number of steps and follows the doubling rule; s is the number of steps."""
from itertools import combinations_with_replacement

PARAMS = {'s': 6}
ANSWER = 63
VARIANTS = [{'s': 4}]


def solve(s=6):
    return 2 ** s - 1


def check(s=6):
    def reach(amounts):
        sums = {0}
        for a in amounts:
            sums |= {v + a for v in sums}
        n = 0
        while n + 1 in sums:
            n += 1
        return n
    if s <= 4:
        return max(reach(c) for c in combinations_with_replacement(range(1, 17), s))
    # the next amount in order can be at most the reach plus one
    best = {1: 1}

    def grow(amounts):
        if len(amounts) == s:
            best[1] = max(best[1], reach(amounts))
            return
        for a in range(amounts[-1], reach(amounts) + 2):
            if reach(amounts + [a]) * 2 ** (s - len(amounts) - 1) >= best[1]:
                grow(amounts + [a])
    grow([1])
    return best[1]
