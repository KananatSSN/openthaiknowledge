"""ข้อ 4 — which of 3, 5, 7, 11, 13 is a zero divisor of Z₂₀? 5 (5·4 = 20).

``solve`` uses gcd; ``check`` searches for a nonzero partner. The answer is the tuple of options that are zero divisors.
"""

from math import gcd

OPTIONS = {1: 3, 2: 5, 3: 7, 4: 11, 5: 13}
PARAMS = {"n": 20}
ANSWER = (2,)
VARIANTS = [{"n": 21}, {"n": 77}, {"n": 26}]


def solve(n=20):
    return tuple(k for k, a in OPTIONS.items() if gcd(a, n) > 1)


def check(n=20):
    return tuple(k for k, a in OPTIONS.items() if any(a * b % n == 0 for b in range(1, n)))
