"""ข้อ 25 — column 1 has a, ?, c, 2 and column 3 has b, ?, d, 1. Row 2 is ?, 3, ?, 0: with 1 and 2 in some order, and column 1 already has 2,
column 3 has 1, so row 2 is 1, 3, 2, 0. Then {a, c} = {0, 3} and {b, d} = {0, 3}, and a ≠ b. (ก) a < c gives b > d: wrong. (ข), (ค)
and (ง) hold, so 3 are true.

``rows`` are the filled numbers (None for a blank). ``check`` fills the table row by row."""
from itertools import permutations, product

PARAMS = {'rows': ((None, None, None, 2), (None, 3, None, 0), (None, None, None, 1), (2, 0, 1, 3))}
ANSWER = 3
VARIANTS = [{'rows': ((None,) * 4, (None,) * 4, (None,) * 4, (2, 0, 1, 3))},
            {'rows': ((0, None, None, None), (None,) * 4, (3, None, None, None), (2, 0, 1, 3))},
            {'rows': ((None, None, None, 1), (None,) * 4, (None, None, None, 2), (3, 2, 1, 0))}]


def claims(grids):
    imp = lambda u, v: not u or v
    good = [True] * 4
    for g in grids:
        a, b, c, d = g[0][0], g[0][2], g[2][0], g[2][2]
        good = [x and y for x, y in zip(good, (imp(a < c, b < d), imp(a > b, c < d), imp(b < d, c < d), a + b == c + d))]
    return sum(good)


def solve(rows):
    def fill(g, k):
        if k == 16:
            yield [tuple(g[4 * i:4 * i + 4]) for i in range(4)]
            return
        if g[k] is not None:
            yield from fill(g, k + 1)
            return
        i, j = divmod(k, 4)
        used = set(g[4 * i:4 * i + 4]) | set(g[j::4])
        for v in range(4):
            if v not in used:
                yield from fill(g[:k] + [v] + g[k + 1:], k + 1)
    grids = list(fill([v for r in rows for v in r], 0))
    assert grids
    return claims(grids)


def check(rows):
    options = [[p for p in permutations(range(4)) if all(r is None or r == v for r, v in zip(row, p))] for row in rows]
    return claims([g for g in product(*options) if all(len(set(col)) == 4 for col in zip(*g))])
