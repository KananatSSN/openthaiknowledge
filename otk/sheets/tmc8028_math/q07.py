"""ข้อ 7 — An odd number must be 2 plus a prime: 101, 103, 107 and 109 are primes, but 105 is not, so 107 fails.

``check`` tries all sums; numbers are the options."""
from math import isqrt

PARAMS = {'numbers': (103, 105, 107, 109, 111)}
ANSWER = 107
VARIANTS = [{'numbers': (73, 75, 81, 85, 89)}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def solve(numbers=(103, 105, 107, 109, 111)):
    bad = tuple(n for n in numbers if not prime(n - 2))
    return bad[0] if len(bad) == 1 else bad


def check(numbers=(103, 105, 107, 109, 111)):
    primes = [p for p in range(max(numbers)) if prime(p)]
    sums = {p + q for p in primes for q in primes}
    bad = tuple(n for n in numbers if n not in sums)
    return bad[0] if len(bad) == 1 else bad

