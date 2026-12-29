"""ข้อ 9 — ab = 3 · 15 = 45, so 2ab = 90.

``check`` finds pairs with that HCF and LCM."""
import math

PARAMS = {'g': 3, 'm': 15, 'k': 2}
ANSWER = 90
VARIANTS = [{'m': 36}, {'g': 5, 'm': 60, 'k': 3}, {'g': 4, 'm': 24}]


def solve(g=3, m=15, k=2):
    return k * g * m


def check(g=3, m=15, k=2):
    values = {k * a * b for a in range(1, m + 1) for b in range(1, m + 1)
              if math.gcd(a, b) == g and math.lcm(a, b) == m}
    assert len(values) == 1
    return values.pop()
