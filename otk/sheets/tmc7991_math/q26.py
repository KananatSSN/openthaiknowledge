"""ข้อ 26 — k and 11 − k have no common factor since 11 is prime, so all ten fractions are in lowest terms: 200.

``check`` looks for common divisors; s is the sum 11 of numerator and denominator."""
PARAMS = {'s': 11}
ANSWER = 200
VARIANTS = [{'s': 12}]


def solve(s=11):
    from math import gcd
    return sum(20 if gcd(k, s) == 1 else 21 for k in range(1, s))


def check(s=11):
    return sum(21 if any(k % d == 0 and (s - k) % d == 0 for d in range(2, s)) else 20 for k in range(1, s))
