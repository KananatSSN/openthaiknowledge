"""ข้อ 10 — in Z₈/⟨4⟩, (⟨4⟩ + 1)⁻¹ = ⟨4⟩ − 1 = ⟨4⟩ + 7 = ⟨4⟩ + 3.

The answer is the smallest representative r of the inverse coset. ``check`` searches for the coset whose sum with ⟨k⟩ + x is ⟨k⟩.
"""

PARAMS = {"n": 8, "k": 4, "x": 1}
ANSWER = 3
VARIANTS = [{"x": 2}, {"n": 12, "k": 3, "x": 2}, {"n": 10, "k": 5, "x": 4}]


def solve(n=8, k=4, x=1):
    from math import gcd
    return (-x) % gcd(n, k)


def check(n=8, k=4, x=1):
    H = {k * i % n for i in range(n)}
    coset = {(h + x) % n for h in H}
    for r in range(n):
        if {(a + r) % n for a in coset} == H:
            return min((h + r) % n for h in H)
    return None
