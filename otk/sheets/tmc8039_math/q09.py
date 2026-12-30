"""ข้อ 9 — P has exactly four prime factors: 136 = 2³ · 17, 198 = 2 · 3² · 11 and 1925 = 5² · 7 · 11 do, 455 and 3553 have only three.

``check`` lists all products; numbers are the five numbers."""
from itertools import combinations_with_replacement
from math import prod

PARAMS = {'numbers': (136, 198, 455, 1925, 3553)}
ANSWER = 2
VARIANTS = [{'numbers': (16, 30, 210, 385, 1001)}]


def solve(numbers=(136, 198, 455, 1925, 3553)):
    bad = 0
    for n in numbers:
        count = 0
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            while n % p == 0:
                n, count = n // p, count + 1
        bad += n != 1 or count != 4
    return bad


def check(numbers=(136, 198, 455, 1925, 3553)):
    products = {prod(c) for c in combinations_with_replacement((2, 3, 5, 7, 11, 13, 17, 19), 4)}
    return sum(n not in products for n in numbers)

