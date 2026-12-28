"""ข้อ 32 — HCF 21 and LCM 1260 add to 1281.

``check`` lists divisors and multiples."""
import math

PARAMS = {'a': 105, 'b': 252}
ANSWER = 1281
VARIANTS = [{'a': 84}, {'b': 180}, {'a': 24, 'b': 90}]


def solve(a=105, b=252):
    return math.gcd(a, b) + math.lcm(a, b)


def check(a=105, b=252):
    g = max(d for d in range(1, a + 1) if a % d == b % d == 0)
    return g + next(n for n in range(b, a * b + 1, b) if n % a == 0)
