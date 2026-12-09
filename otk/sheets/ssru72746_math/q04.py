"""ข้อ 4 — which of 5, 7, 9, 11, 19 is a zero divisor of Z₂₄? Exactly those sharing a factor with 24: 9 (9·8 = 72 ≡ 0).

``solve`` uses gcd; ``check`` searches for a nonzero partner. The answer is the tuple of options that are zero divisors.
"""

from math import gcd

OPTIONS = {1: 5, 2: 7, 3: 9, 4: 11, 5: 19}
PARAMS = {"n": 24}
ANSWER = (3,)
VARIANTS = [{"n": 35}, {"n": 45}, {"n": 38}]


def solve(n=24):
    return tuple(k for k, a in OPTIONS.items() if gcd(a, n) > 1)


def check(n=24):
    return tuple(k for k, a in OPTIONS.items() if any(a * b % n == 0 for b in range(1, n)))
