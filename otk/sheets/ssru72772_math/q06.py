"""ข้อ 6 — xₙ → L (L = 1) ⇒ xₙ² + 1 → L² + 1 = 2 (|xₙ² − L²| = |xₙ − L||xₙ + L| ≤ (2|L| + 1)|xₙ − L| eventually).

A proof by definition; the answer records the limit. ``check`` evaluates at xₙ = L + 1/n far out.
"""

PARAMS = {"L": 1.0}
ANSWER = 2.0
VARIANTS = [{"L": 0.0}, {"L": -3.0}, {"L": 0.5}]
TOL = 1e-6
NOTE = "A proof by definition; recorded as the limit."


def solve(L=1.0):
    return L * L + 1


def check(L=1.0):
    n = 10 ** 9
    return round((L + 1 / n) ** 2 + 1, 6)
