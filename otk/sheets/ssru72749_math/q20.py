"""ข้อ 20 — Z₂ × Z₁₁/⟨(1, 0)⟩ ≅ Z₁₁, which has φ(11) = 10 generators.

The answer is the count. ``check`` forms the cosets of ⟨(1, 0)⟩ and counts the cosets whose multiples give every coset.
"""

import math

PARAMS = {"m": 2, "n": 11}
ANSWER = 10
VARIANTS = [{"m": 3, "n": 7}, {"m": 2, "n": 9}, {"m": 4, "n": 6}]


def solve(m=2, n=11):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def check(m=2, n=11):
    def coset(a, b):
        return frozenset(((a + i) % m, b % n) for i in range(m))

    cosets = {coset(a, b) for a in range(m) for b in range(n)}
    count = 0
    for C in cosets:
        a, b = min(C)
        if len({coset(k * a, k * b) for k in range(len(cosets))}) == len(cosets):
            count += 1
    return count
