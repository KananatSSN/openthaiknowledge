"""ข้อ 31 — ab = HCF × LCM = 12·1800 = 21,600.

``check`` finds a pair with that HCF and LCM."""
import math

PARAMS = {'g': 12, 'm': 1800}
ANSWER = 21_600
VARIANTS = [{'m': 720}, {'g': 5, 'm': 300}, {'g': 18, 'm': 540}]


def solve(g=12, m=1800):
    return g * m


def check(g=12, m=1800):
    divisors = [d for d in range(g, m + 1, g) if m % d == 0]
    values = {a * b for a in divisors for b in divisors if a > b and math.gcd(a, b) == g and math.lcm(a, b) == m}
    assert len(values) == 1
    return values.pop()
