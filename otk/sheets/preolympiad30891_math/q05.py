"""ข้อ 5 — gcd(a, 10) = 5 makes a an odd multiple of 5, so 2a is a multiple of 10 and the gcd is 10.

gcd(a, n) = g, then gcd(ka, n). ``check`` tries many a and finds one common value."""
import math

PARAMS = {'n': 10, 'g': 5, 'k': 2}
ANSWER = 10
VARIANTS = [{'n': 21, 'g': 7, 'k': 3}, {'n': 6, 'g': 2, 'k': 3}, {'n': 15, 'g': 5, 'k': 2}]


def solve(n=10, g=5, k=2):
    return g * math.gcd(k, n // g)               # a = g·m with gcd(m, n/g) = 1


def check(n=10, g=5, k=2):
    found = {math.gcd(k * a, n) for a in range(1, 500) if math.gcd(a, n) == g}
    assert len(found) == 1
    return found.pop()
