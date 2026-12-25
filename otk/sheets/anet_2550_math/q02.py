"""ข้อ 2 — ก: x = 7 gives 57 = 3·19, not a prime, so it is false. ข: the negation is right.

``poly`` are the coefficients of x² + x + 1 and ``last`` the end of ข ('and' for ~Q ∧ ~R, 'or' for ~Q ∨ ~R). The answer is (ก, ข). ``check``
tests the primes below 100 and a truth table."""
from itertools import product

PARAMS = {'poly': (1, 1, 1), 'last': 'and'}
ANSWER = (False, True)
VARIANTS = [{'last': 'or'}, {'poly': (0, 1, 0)}, {'poly': (1, 0, 2), 'last': 'or'}]


def solve(poly, last):
    a, b, c = poly
    prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    return all(prime(a * x * x + b * x + c) for x in (2, 3, 5, 7)), last == 'and'


def check(poly, last):
    sieve = [n for n in range(2, 10100) if n < 4 or all(n % d for d in range(2, int(n ** 0.5) + 1))]
    primes = set(sieve)
    first = all(poly[0] * x * x + poly[1] * x + poly[2] in primes for x in sieve if x < 100)
    same = True
    for p, q, r in product((True, False), repeat=3):      # for one x
        tail = (not q and not r) if last == 'and' else (not q or not r)
        same &= (not (not p or q or r)) == (p and tail)
    return first, same
