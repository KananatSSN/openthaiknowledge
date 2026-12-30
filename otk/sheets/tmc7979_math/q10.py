"""ข้อ 10 — All ten digits are used; 1 to 5 are the tens and 0, 6, 7, 8, 9 the ones: 150 + 30 = 180.

``check`` tries all choices of the tens digits; pairs is the number of two-digit numbers."""
from itertools import combinations

PARAMS = {'pairs': 5}
ANSWER = 180
VARIANTS = [{'pairs': 4}]


def solve(pairs=5):
    ones = [0] + list(range(pairs + 1, 2 * pairs))
    return 10 * sum(range(1, pairs + 1)) + sum(ones)


def check(pairs=5):
    best = 10 ** 6
    for tens in combinations(range(1, 10), pairs):
        rest = [d for d in range(10) if d not in tens]
        best = min(best, 10 * sum(tens) + sum(rest[:pairs]))
    return best

