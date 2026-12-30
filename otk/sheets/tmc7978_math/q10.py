"""ข้อ 10 — All ten digits are used; 5 to 9 are the tens and 0 to 4 the ones: 350 + 10 = 360.

``check`` tries all choices of the tens digits; pairs is the number of two-digit numbers."""
from itertools import combinations

PARAMS = {'pairs': 5}
ANSWER = 360
VARIANTS = [{'pairs': 4}]


def solve(pairs=5):
    return 10 * sum(range(10 - pairs, 10)) + sum(range(10 - 2 * pairs, 10 - pairs))


def check(pairs=5):
    best = 0
    for tens in combinations(range(1, 10), pairs):
        rest = [d for d in range(10) if d not in tens]
        best = max(best, 10 * sum(tens) + sum(rest[-pairs:]))
    return best

