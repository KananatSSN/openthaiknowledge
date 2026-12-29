"""ข้อ 21 — The median is 12, so the mean is 13 and the sum 91; the other six add to 80 and x = 11.

``check`` tries whole numbers."""
import statistics

PARAMS = {'rest': (4, 6, 12, 16, 20, 22), 'more': 1}
ANSWER = 11
VARIANTS = [{'rest': (4, 6, 12, 16, 21, 24)}, {'rest': (3, 6, 12, 15, 20, 26), 'more': 1},
            {'rest': (5, 8, 14, 18, 21, 25), 'more': 1}]


def solve(rest=(4, 6, 12, 16, 20, 22), more=1):
    return 7 * (rest[2] + more) - sum(rest)      # x is third, so rest[2] is the median


def check(rest=(4, 6, 12, 16, 20, 22), more=1):
    x, = [x for x in range(rest[1], rest[2] + 1)
          if sum(rest) + x == 7 * (statistics.median(rest + (x,)) + more)]
    return x
