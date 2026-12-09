"""ข้อ 2 — A | B | C | D (distinct): A divides all four, so HCF = A, and all four divide D, so LCM = D: both statements true (option 2).

The answer is (① true, ② true). ``solve`` uses the chain; ``check`` tests every chain of distinct numbers up to 60.
"""

from math import gcd, lcm

PARAMS = {"limit": 60}
ANSWER = (True, True)
VARIANTS = [{"limit": 20}, {"limit": 30}, {"limit": 90}]


def solve(limit=60):
    return (True, True) if limit >= 8 else None


def check(limit=60):
    one = two = True
    for a in range(1, limit + 1):
        for b in range(2 * a, limit + 1, a):
            for c in range(2 * b, limit + 1, b):
                for d in range(2 * c, limit + 1, c):
                    one &= gcd(gcd(a, b), gcd(c, d)) == a
                    two &= lcm(a, b, c, d) == d
    return (one, two)
