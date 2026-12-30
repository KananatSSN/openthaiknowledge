"""ข้อ 9 — 12221 = 11 · 11 · 101 is not prime, so the sum is 13331 + 15551 + 16661 + 19991 = 65534.

``check`` tests the numbers for primes; numbers are the five numbers."""
from math import isqrt

PARAMS = {'numbers': (12221, 13331, 15551, 16661, 19991)}
ANSWER = 65534
VARIANTS = [{'numbers': (11, 101, 1001, 10007)}]


def solve(numbers=(12221, 13331, 15551, 16661, 19991)):
    return sum(numbers) - next(n for n in numbers if n > 11 and n % 11 == 0)


def check(numbers=(12221, 13331, 15551, 16661, 19991)):
    primes = [n for n in numbers if all(n % d for d in range(2, isqrt(n) + 1))]
    assert len(primes) == len(numbers) - 1
    return sum(primes)

