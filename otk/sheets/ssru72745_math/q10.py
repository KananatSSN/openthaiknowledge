"""ข้อ 10 — |Z₁₀/⟨3⟩|: ∘(3) = 10/gcd(10, 3) = 10, so the quotient has 10/10 = 1 element.

The answer is the count. ``check`` builds ⟨k⟩ and counts its cosets by brute force.
"""

from math import gcd

PARAMS = {"n": 10, "k": 3}
ANSWER = 1
VARIANTS = [{"n": 10, "k": 4}, {"n": 12, "k": 8}, {"n": 9, "k": 3}]


def solve(n=10, k=3):
    return n // (n // gcd(n, k))


def check(n=10, k=3):
    H = {k * i % n for i in range(n)}
    return len({frozenset((h + g) % n for h in H) for g in range(n)})
