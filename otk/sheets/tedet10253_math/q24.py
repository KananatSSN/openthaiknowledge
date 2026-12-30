"""ข้อ 24 — 72 − 55.

``check`` fills the boxes; s is the sum around a circle."""
from itertools import combinations, permutations

PARAMS = {'s': 24}
ANSWER = 17
VARIANTS = [{'s': 23}]


def solve(s=24):
    return 3 * s - sum(range(1, 11))


def check(s=24):
    found = set()
    for a, b in permutations(range(1, 11), 2):
        rest = set(range(1, 11)) - {a, b}
        for left in combinations(rest, 3):
            if sum(left) + a == s:
                for middle in combinations(rest - set(left), 2):
                    if sum(middle) + a + b == s and sum(rest - set(left) - set(middle)) + b == s:
                        found.add(a + b)
    return found.pop() if len(found) == 1 else None

