"""ข้อ 12 — p = 24/100 and q = 15/36, so p + q < 1 and p − q < 0.25: two of the statements are true.

``check`` counts primes and dice; N is the 100, two = True also counts the even prime 2."""
from fractions import Fraction
from itertools import product

PARAMS = {'N': 100, 'two': False}
ANSWER = 'ข, ง'
VARIANTS = [{'N': 3, 'two': True}]


def solve(N=100, two=False):
    # the comparisons are multiplied by 36N
    p = 36 * (two + sum(all(n % d for d in range(3, int(n ** 0.5) + 1, 2)) for n in range(3, N + 1, 2)))
    q = N * (1 + 2 + 4 + 6 + 2)
    good = (p + q > 36 * N, p + q < 36 * N, p - q > 18 * N, p - q < 9 * N)
    return ', '.join(k for k, ok in zip('กขคง', good) if ok)


def check(N=100, two=False):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, n))
    p = Fraction(sum(prime(n) and (two or n % 2 == 1) for n in range(1, N + 1)), N)
    q = Fraction(sum(prime(a + b) for a, b in product(range(1, 7), repeat=2)), 36)
    good = (p + q > 1, p + q < 1, p - q > Fraction(1, 2), p - q < Fraction(1, 4))
    return ', '.join(k for k, ok in zip('กขคง', good) if ok)
