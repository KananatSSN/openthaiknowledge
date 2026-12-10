"""ข้อ 5 — xₙ → L (L = −2) ⇒ 1/(1 + xₙ²) → 1/(1 + L²) = 1/5 (|1/(1 + xₙ²) − 1/(1 + L²)| ≤ |xₙ − L||xₙ + L|).

A "show that" item; the answer records the limit. ``check`` evaluates at xₙ = L + 1/n far out.
"""

PARAMS = {"L": -2.0}
ANSWER = 0.2
VARIANTS = [{"L": 0.0}, {"L": 3.0}, {"L": 0.5}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the limit."


def solve(L=-2.0):
    return 1 / (1 + L * L)


def check(L=-2.0):
    n = 10 ** 9
    return round(1 / (1 + (L + 1 / n) ** 2), 6)
