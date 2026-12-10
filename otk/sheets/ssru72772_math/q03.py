"""ข้อ 3 — Σₖ₌₁ⁿ k rᵏ = r(1 − (n + 1)rⁿ + nrⁿ⁺¹)/(1 − r)²; for r = 2 this is 2ⁿ⁺¹(n − 1) + 2 (proved by induction).

A proof item; the answer records the sum at n = 10 (2¹¹·9 + 2 = 18434). ``solve`` uses the closed form; ``check`` adds the terms.
"""

from fractions import Fraction

PARAMS = {"r": 2, "n": 10}
ANSWER = 18434
VARIANTS = [{"n": 1}, {"n": 20}, {"r": 3, "n": 6}]
NOTE = "A proof by induction; recorded as the identity's value at n = 10 (the variants change n and r)."


def solve(r=2, n=10):
    r = Fraction(r)
    out = r * (1 - (n + 1) * r ** n + n * r ** (n + 1)) / (1 - r) ** 2
    return int(out) if out.denominator == 1 else float(out)


def check(r=2, n=10):
    return sum(k * r ** k for k in range(1, n + 1))
