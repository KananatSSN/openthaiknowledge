"""ข้อ 4 — A³ = 24200B with A = 110 and B = 55.

``check`` finds the smallest A from the primes; m is the 1100."""
from fractions import Fraction

PARAMS = {'m': 1100}
ANSWER = 165
VARIANTS = [{'m': 2200}]


def solve(m=1100):
    A = next(a for a in range(1, 100000) if a ** 3 % (22 * m) == 0)
    return A + A ** 3 // (22 * m)


def check(m=1100):
    n, A, p = 22 * m, 1, 2
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        A *= p ** ((e + 2) // 3)
        p += 1
    B = Fraction(A ** 3, 22 * m)
    return A + B if B.denominator == 1 else None

