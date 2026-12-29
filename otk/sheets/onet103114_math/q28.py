"""ข้อ 28 — The middle two add to 10 and 6 comes twice, so they are 4 and 6, the largest is 6 and the smallest 2: 18.

``check`` tries all sets of four whole numbers."""
import statistics
from itertools import combinations_with_replacement

PARAMS = {'mode': 6, 'median': 5, 'spread': 4}
ANSWER = 18
VARIANTS = [{'mode': 8, 'median': 7, 'spread': 5}, {'mode': 10, 'median': 8, 'spread': 7},
            {'mode': 9, 'median': 8, 'spread': 6}]


def solve(mode=6, median=5, spread=4):
    assert mode > median                         # so the two equal values are the largest
    return (mode - spread) + 2 * median + mode


def check(mode=6, median=5, spread=4):
    sums = {sum(d) for d in combinations_with_replacement(range(1, 25), 4)
            if statistics.multimode(d) == [mode] and statistics.median(d) == median and d[-1] - d[0] == spread}
    total, = sums
    return total
