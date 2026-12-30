"""ข้อ 19 — There is no prime in 200–209, 620–629 or 840–849, so the values are equal and all three statements are wrong.

The answer is the option letter; ``check`` multiplies the primes; third is the pair in statement 3."""
from math import isqrt, prod

PARAMS = {'third': (840, 850)}
ANSWER = 'D'
VARIANTS = [{'third': (840, 855)}]


def solve(third=(840, 850)):
    def prime(n):
        return all(n % d for d in range(2, isqrt(n) + 1))
    good = [any(prime(n) for n in range(a, b)) for a, b in ((200, 210), (620, 630), third)]
    return 'E' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'D'


def check(third=(840, 850)):
    top = 1000
    sieve = [False, False] + [True] * top
    for p in range(2, top):
        for q in range(p * p, top, p):
            sieve[q] = False

    def value(n):
        return prod(p for p in range(n) if sieve[p])
    good = [value(a) < value(b) for a, b in ((200, 210), (620, 630), third)]
    return 'E' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'D'

