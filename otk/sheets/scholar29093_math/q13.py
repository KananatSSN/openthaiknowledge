"""ข้อ 13 — Two digits whose sum is ≡ 1 (mod 3) are left out: 3 pairs with 0 (720 numbers each) and 7 without (600 each): 6360.

``check`` lists the numbers; top is the largest digit."""
from itertools import combinations, permutations
from math import factorial

PARAMS = {'top': 7}
ANSWER = 6360
VARIANTS = [{'top': 6}]


def solve(top=7):
    total = 0
    for out in combinations(range(top + 1), top - 5):
        if (sum(range(top + 1)) - sum(out)) % 3 == 0:
            total += factorial(6) - (0 if 0 in out else factorial(5))
    return total


def check(top=7):
    return sum(p[0] != 0 and int(''.join(map(str, p))) % 3 == 0 for p in permutations(range(top + 1), 6))
