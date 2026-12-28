"""ข้อ 60 — 1 is the least positive integer; primes, integers and rationals have no such extreme.

``N`` is any proposed extreme. ``check`` compares the extremes on two growing ranges."""
from fractions import Fraction

PARAMS = {'N': 30}
ANSWER = 'ง'
VARIANTS = [{'N': 10}, {'N': 50}, {'N': 80}]


def solve(N=30):
    product_plus_one, p = 1, 2
    while p <= N:                                # Euclid: a prime factor beyond N
        if all(p % d for d in range(2, p)):
            product_plus_one *= p
        p += 1
    product_plus_one += 1
    bigger_prime = all(product_plus_one % d for d in range(2, N + 1))
    truth = {'ก': not bigger_prime, 'ข': not -N - 1 < -N, 'ค': not Fraction(-N) - 1 < -N, 'ง': 1 - 1 < 1}
    return ', '.join(k for k, t in truth.items() if t)


def check(N=30):
    small, large = N, 3 * N

    def primes(n):
        return [p for p in range(2, n) if all(p % d for d in range(2, p))]

    truth = {'ก': max(primes(small)) == max(primes(large)), 'ข': min(range(-small, 5)) == min(range(-large, 5)),
             'ค': Fraction(-small, 7) == Fraction(-large, 7), 'ง': min(range(1, small)) == min(range(1, large))}
    return ', '.join(k for k, t in truth.items() if t)
