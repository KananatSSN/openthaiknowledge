"""ข้อ 9 — gcd(a, 30) = 6 means a = 6k with 5 ∤ k, k ≤ 50: 50 − 10 = 40.

The answer is |B|. ``solve`` counts k; ``check`` tests every a."""

PARAMS = {'n': 300, 'm': 30, 'g': 6}
ANSWER = 40
VARIANTS = [{'n': 100}, {'g': 10}, {'m': 42, 'g': 6, 'n': 420}]


def solve(n=300, m=30, g=6):
    from math import gcd
    return sum(1 for k in range(1, n // g + 1) if gcd(k, m // g) == 1)


def check(n=300, m=30, g=6):
    from math import gcd
    return sum(1 for a in range(1, n + 1) if gcd(a, m) == g)
