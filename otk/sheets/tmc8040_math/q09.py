"""ข้อ 9 — P has exactly four prime factors: 136 = 2³ · 17, 198 = 2 · 3² · 11 and 1925 = 5² · 7 · 11 do, 455 and 3553 have only three.

``check`` lists all products; draws is the number of cards noted."""
from itertools import combinations_with_replacement
from math import prod

PARAMS = {'draws': 4}
ANSWER = 2
VARIANTS = [{'draws': 3}]


def solve(draws=4):
    bad = 0
    for n in (136, 198, 455, 1925, 3553):
        count, p = 0, 2
        while n > 1:
            while n % p == 0:
                n //= p
                count += 1
            p += 1
        bad += count != draws
    return bad


def check(draws=4):
    values = {prod(c) for c in combinations_with_replacement((2, 3, 5, 7, 11, 13, 17, 19), draws)}
    return sum(n not in values for n in (136, 198, 455, 1925, 3553))
