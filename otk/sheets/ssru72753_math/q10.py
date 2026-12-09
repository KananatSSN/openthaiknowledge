"""ข้อ 1.10 — Z₁₀₀/⟨20⟩: ⟨20⟩ has order 5, the quotient is cyclic of order 20 with φ(20) = 8 generators.

The answer is the count. ``check`` forms the cosets and tests each for generating the quotient.
"""

from math import gcd

PARAMS = {"n": 100, "k": 20}
ANSWER = 8
VARIANTS = [{"k": 25}, {"n": 36, "k": 8}, {"n": 30, "k": 6}]


def solve(n=100, k=20):
    q = gcd(n, k)
    return sum(1 for a in range(1, q + 1) if gcd(a, q) == 1)


def check(n=100, k=20):
    H = {k * j % n for j in range(n)}

    def coset(x):
        return frozenset((x + h) % n for h in H)

    cosets = {coset(x) for x in range(n)}
    return sum(1 for C in cosets if len({coset(j * min(C)) for j in range(len(cosets))}) == len(cosets))
