"""ข้อ 7 — Σₙ≥₁ n(−1)ⁿ⁺¹ xⁿ⁺¹/3ⁿ⁺¹ = (x/(3 + x))² for |x| < 3 (with u = x/3: u²Σ n(−u)ⁿ⁻¹ = u²/(1 + u)²).

A "show that" item; the answer records the sum at x = 1: 1/16. ``solve`` uses the closed form; ``check`` adds 3000 terms.
"""

PARAMS = {"x": 1.0}
ANSWER = 1 / 16
VARIANTS = [{"x": 2.0}, {"x": -1.0}, {"x": 2.5}]
TOL = 1e-9
NOTE = "A 'show that' item; recorded as the series' value at x = 1."


def solve(x=1.0):
    return (x / (3 + x)) ** 2


def check(x=1.0):
    return sum(n * (-1) ** (n + 1) * (x / 3) ** (n + 1) for n in range(1, 3001))
