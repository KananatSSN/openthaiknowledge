"""ข้อ 31 — The mode is 5, below the median 6, so the two smallest are 5 and the largest is 5 + 7 = 12.

``check`` tries all sets of five whole numbers."""
import statistics
from itertools import combinations_with_replacement

PARAMS = {'median': 6, 'spread': 7, 'less': 1}
ANSWER = 12
VARIANTS = [{'spread': 5}, {'median': 9}, {'median': 8, 'less': 3, 'spread': 9}]


def solve(median=6, spread=7, less=1):
    return median - less + spread


def check(median=6, spread=7, less=1):
    largest, = {d[-1] for d in combinations_with_replacement(range(1, median + spread + 1), 5)
                if d[2] == median and d[-1] - d[0] == spread and statistics.multimode(d) == [median - less]}
    return largest
