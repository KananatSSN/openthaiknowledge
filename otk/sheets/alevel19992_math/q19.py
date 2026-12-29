"""ข้อ 19 — a = 8/20 = 40%, b = 9/15 = 60% and c = 10/20 = 50%, so the order from high to low is b, c, a.

``table`` has one row per fruit shown. ``check`` compares cross products."""
from functools import cmp_to_key

PARAMS = {'table': ((8, 4, 8), (5, 9, 1), (3, 7, 10))}
ANSWER = 'b, c, a'
VARIANTS = [{'table': ((14, 4, 2), (5, 9, 1), (3, 7, 10))}, {'table': ((8, 4, 8), (5, 6, 4), (3, 2, 15))},
            {'table': ((10, 4, 6), (9, 3, 3), (3, 9, 8))}]


def solve(table=((8, 4, 8), (5, 9, 1), (3, 7, 10))):
    rate = {'abc'[i]: row[i] / sum(row) for i, row in enumerate(table)}
    return ', '.join(sorted(rate, key=rate.get, reverse=True))


def check(table=((8, 4, 8), (5, 9, 1), (3, 7, 10))):
    def order(i, j):
        return table[j][j] * sum(table[i]) - table[i][i] * sum(table[j])
    return ', '.join('abc'[i] for i in sorted(range(3), key=cmp_to_key(order)))
