"""ข้อ 19 — {1, 4, 5} and {2, 3, 5} are the only sets, so the chance is 2/120 = 1/60.

``check`` lists draws in order."""
from itertools import combinations, permutations

PARAMS = {'slips': 10, 'total': 10, 'highest': 5}
ANSWER = 1 / 60
VARIANTS = [{'highest': 7}, {'total': 9}]


def solve(slips=10, total=10, highest=5):
    draws = list(combinations(range(1, slips + 1), 3))
    return sum(sum(d) == total and max(d) <= highest for d in draws) / len(draws)


def check(slips=10, total=10, highest=5):
    good = sum(1 for a in range(1, highest + 1) for b in range(1, highest + 1)
               if a != b and 1 <= total - a - b <= highest and total - a - b not in (a, b))
    return good / sum(1 for _ in permutations(range(slips), 3))
