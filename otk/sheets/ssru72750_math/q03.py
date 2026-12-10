"""ข้อ 3 — of 7, 6, 4, 3, 2 in Z₁₂ only 7 (a unit) is not a zero divisor.

``solve`` uses gcd; ``check`` searches for a nonzero partner. The answer is the tuple of options that are not zero divisors.
"""

from math import gcd

OPTIONS = {1: 7, 2: 6, 3: 4, 4: 3, 5: 2}
PARAMS = {"n": 12}
ANSWER = (1,)
VARIANTS = [{"n": 14}, {"n": 21}, {"n": 35}]


def solve(n=12):
    return tuple(k for k, a in OPTIONS.items() if gcd(a, n) == 1)


def check(n=12):
    return tuple(k for k, a in OPTIONS.items() if not any(a * b % n == 0 for b in range(1, n)))
