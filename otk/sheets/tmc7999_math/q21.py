"""ข้อ 21 — 39p = (n − 1)(n + 1): p = 5, 37 and 41 give 14², 38² and 40².

``check`` tests the primes one by one; k is the 39."""
from math import isqrt

PARAMS = {'k': 39}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=39):
    found = set()
    for d in range(1, 2 * k + 1):                           # p divides one of the factors, the other divides k (or 2k is a safe bound)
        for other in (d - 2, d + 2):
            if other > 0 and d * other % k == 0:
                p = d * other // k
                if p > 1 and all(p % t for t in range(2, isqrt(p) + 1)):
                    found.add(p)
    return len(found)


def check(k=39):
    return sum(isqrt(k * p + 1) ** 2 == k * p + 1 for p in range(2, 5000) if all(p % t for t in range(2, isqrt(p) + 1)))

