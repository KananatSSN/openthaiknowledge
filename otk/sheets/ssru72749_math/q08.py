"""ข้อ 8 — of 1, 3, 5, 7, 9 in Z₁₀, only 5 (gcd(5, 10) = 5) is not a generator.

``solve`` uses gcd; ``check`` generates each cyclic subgroup. The answer is the tuple of non-generators.
"""

from math import gcd

OPTIONS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}
PARAMS = {"n": 10}
ANSWER = (3,)
VARIANTS = [{"n": 12}, {"n": 14}, {"n": 11}]


def solve(n=10):
    return tuple(k for k, a in OPTIONS.items() if gcd(a, n) != 1)


def check(n=10):
    return tuple(k for k, a in OPTIONS.items() if len({a * j % n for j in range(n)}) != n)
