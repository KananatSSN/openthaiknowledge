"""ข้อ 28 — 10! = 2⁸ · 3⁴ · 5² · 7 and each number is one prime power: 256 + 81 + 25 + 7 = 369.

``check`` searches the divisors; n is the 10."""
from math import factorial, gcd, lcm

PARAMS = {'n': 10}
ANSWER = 369
VARIANTS = [{'n': 7}]


def solve(n=10):
    m, total = factorial(n), 0
    for p in (2, 3, 5, 7):
        q = 1
        while m % p == 0:
            m, q = m // p, q * p
        total += q
    return total


def check(n=10):
    m = factorial(n)
    whole = [d for d in range(2, 5000) if m % d == 0 and gcd(d, m // d) == 1]
    found = set()
    for i, d in enumerate(whole):
        for j in range(i + 1, len(whole)):
            c = whole[j]
            if gcd(c, d) == 1:
                for b in whole[j + 1:]:
                    if gcd(b, c * d) == 1:
                        a = m // (b * c * d)
                        if a > b and gcd(a, b * c * d) == 1 and lcm(a, b, c, d) == m:
                            found.add(a + b + c + d)
    assert len(found) == 1
    return found.pop()

