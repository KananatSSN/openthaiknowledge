"""ข้อ 29 — The last digit is 1 or 9 and the other three places take 5·4·3 digits: 120.

``check`` writes the numbers."""
from itertools import permutations
from math import perm

PARAMS = {'digits': (1, 2, 4, 6, 8, 9), 'length': 4}
ANSWER = 120
VARIANTS = [{'digits': (1, 2, 3, 4, 5)}, {'length': 3}, {'digits': (2, 4, 5, 6, 7, 8, 9), 'length': 5}]


def solve(digits=(1, 2, 4, 6, 8, 9), length=4):
    return sum(d % 2 for d in digits) * perm(len(digits) - 1, length - 1)


def check(digits=(1, 2, 4, 6, 8, 9), length=4):
    numbers = {int(''.join(map(str, p))) for p in permutations(digits, length)}
    return sum(n % 2 for n in numbers)
