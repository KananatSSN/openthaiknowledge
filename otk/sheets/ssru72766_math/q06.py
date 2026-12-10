"""ข้อ 5 — xₙ → L (L = 1) ⇒ xₙ/nᵖ → 0 (p = 2): |xₙ| ≤ M, so |xₙ/n²| ≤ M/n² → 0.

A "show that" item; the answer records the limit for xₙ = L + 1/n. ``solve`` uses the bound (the limit is L when p = 0); ``check``
evaluates far out.
"""

PARAMS = {"L": 1.0, "p": 2.0}
ANSWER = 0.0
VARIANTS = [{"L": -4.0}, {"p": 0.5}, {"p": 0.0}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the limit for one sequence xₙ → L."


def solve(L=1.0, p=2.0):
    return L if p == 0 else 0.0


def check(L=1.0, p=2.0):
    n = 10 ** 14
    return round((L + 1 / n) / n ** p, 6)
