"""ข้อ 13 — two weighings cannot tell all cases of 4 coins apart, but coins {1, 2}, {1, 3} and {2, 3, 4} together do: 3.

``n`` is the 4 coins. ``solve`` looks for a fixed set of weighings; ``check`` lets each weighing depend on the earlier ones."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 3
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 3}]


def solve(n):
    k = 0
    while True:
        for pans in combinations(range(1, 2 ** n), k):
            if len({tuple((p & false).bit_count() for p in pans) for false in range(2 ** n)}) == 2 ** n:
                return k
        k += 1


def check(n):
    def enough(cases, k):
        if len(cases) == 1:
            return True
        if k == 0 or len(cases) > (n + 1) ** k:
            return False
        for pan in range(1, 2 ** n):
            groups = {}
            for c in cases:
                groups.setdefault((pan & c).bit_count(), []).append(c)
            if len(groups) > 1 and all(enough(g, k - 1) for g in groups.values()):
                return True
        return False
    k = 0
    while not enough(list(range(2 ** n)), k):
        k += 1
    return k
