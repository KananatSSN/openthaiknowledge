"""ข้อ 26 — every set has mean 10; the squared deviations add to 12, 36 and 60, so a < b < c.

The answer is the names in increasing order of standard deviation. ``solve`` uses ``statistics.pstdev``;
``check`` compares exact sums of squared deviations."""

import statistics
from fractions import Fraction

PARAMS = {'sets': (('a', (8, 9, 9, 10, 10, 10, 11, 11, 12)), ('b', (7, 8, 8, 9, 10, 11, 12, 12, 13)),
                   ('c', (6, 7, 8, 9, 10, 11, 12, 13, 14)))}
ANSWER = ('a', 'b', 'c')
VARIANTS = [{'sets': (('a', (1, 5, 9)), ('b', (4, 5, 6)), ('c', (3, 5, 7)))},
            {'sets': (('a', (0, 10)), ('b', (4, 6)), ('c', (2, 8)))},
            {'sets': (('a', (5, 5, 5, 5)), ('b', (1, 9, 5, 5)), ('c', (2, 8, 4, 6)))}]


def solve(sets=PARAMS['sets']):
    return tuple(n for n, d in sorted(sets, key=lambda t: statistics.pstdev(t[1])))


def check(sets=PARAMS['sets']):
    def ss(d):
        m = Fraction(sum(d), len(d))
        return sum((x - m) ** 2 for x in d) / len(d)
    return tuple(n for n, d in sorted(sets, key=lambda t: ss(t[1])))
