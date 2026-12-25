"""ข้อ 48 — F(x, 0) = x + 1, F(0, y) = F(1, y − 1). F(x, 1) = x + 2, so F(3, 1) = 5; F(x, 2) = 2x + 3, so F(1, 2) = 5. The sum is 10.

``pairs`` are the two places asked. ``check`` runs the printed rule."""
from functools import lru_cache

PARAMS = {'pairs': ((1, 2), (3, 1))}
ANSWER = 10
VARIANTS = [{'pairs': ((2, 2), (0, 1))}, {'pairs': ((0, 3), (1, 0))}, {'pairs': ((4, 2), (2, 3))}]


def solve(pairs):
    rows = {0: lambda x: x + 1, 1: lambda x: x + 2, 2: lambda x: 2 * x + 3, 3: lambda x: 2 ** (x + 3) - 3}
    return sum(rows[y](x) for x, y in pairs)


def check(pairs):
    @lru_cache(None)
    def F(x, y):
        if y == 0:
            return x + 1
        if x == 0:
            return F(1, y - 1)
        return F(F(x - 1, y), y - 1)
    return sum(F(x, y) for x, y in pairs)
