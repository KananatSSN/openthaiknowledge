"""ข้อ 18 — 30 divides 60, so the HCF is 30, the LCM is 60 and they differ by 30.

``check`` lists divisors and multiples."""
import math

PARAMS = {'a': 30, 'b': 60}
ANSWER = 30
VARIANTS = [{'a': 24}, {'a': 18, 'b': 45}, {'a': 7, 'b': 9}]


def solve(a=30, b=60):
    return math.lcm(a, b) - math.gcd(a, b)


def check(a=30, b=60):
    g = max(d for d in range(1, a + 1) if a % d == 0 and b % d == 0)
    m = next(n for n in range(b, a * b + 1, b) if n % a == 0)
    return m - g
