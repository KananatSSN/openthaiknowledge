"""ข้อ 28 — 7 goes to 7; 5 to 5 or 10; 3 to 3, 6, 9; 2 to an even number. 5·3·2 = 30 less those that share 6 (2) or 10 (3): 25.

B is 1 to ``n``. ``check`` lists the one-to-one functions."""
from itertools import permutations
from math import gcd

PARAMS = {'n': 10}
ANSWER = 25
VARIANTS = [{'n': 7}, {'n': 8}, {'n': 14}]


def solve(n):
    def count(primes, used):
        if not primes:
            return 1
        p = primes[0]
        return sum(count(primes[1:], used | {v}) for v in range(p, n + 1, p) if v not in used)
    return count((7, 5, 3, 2), frozenset())


def check(n):
    return sum(all(gcd(a, v) > 1 for a, v in zip((2, 3, 5, 7), f)) for f in permutations(range(1, n + 1), 4))
