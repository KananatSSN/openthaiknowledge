"""ข้อ 21 — 2 and 5 are among the primes; the others have a product ending in 7: 7 · 31 (sum 45) and 19 · 23 or 13 · 29 (sum 49).
Two options are possible.

``check`` lists all sets of four primes up to 47; end is the 70."""
from itertools import combinations
from math import isqrt

PARAMS = {'end': 70}
ANSWER = (45, 49)
VARIANTS = [{'end': 30}]

OPTIONS = (41, 43, 45, 47, 49)


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def solve(end=70):
    # the product ends in one 0 only, so it is 10 times two odd primes other than 5
    found = {7 + a + b for a in range(3, 48) for b in range(a + 1, 48) if prime(a) and prime(b) and a != 5 != b and a * b % 10 == end // 10}
    return tuple(v for v in OPTIONS if v in found)


def check(end=70):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    found = {sum(c) for c in combinations(primes, 4) if c[0] * c[1] * c[2] * c[3] % 100 == end}
    return tuple(v for v in OPTIONS if v in found)

