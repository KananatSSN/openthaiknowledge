"""ข้อ 5 — xₙ → L ⇒ xₙ − xₙ₊₁ → L − L = 0.

A proof item; the answer records lim (xₙ − xₙ₊₁) for xₙ = L + c(−1)ⁿ/n ((L, c) = (3, 2)): 0. ``check`` evaluates far out.
"""

PARAMS = {"L": 3.0, "c": 2.0}
ANSWER = 0.0
VARIANTS = [{"L": -1.0}, {"c": 50.0}, {"L": 0.0, "c": -7.0}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit for one convergent sequence."


def solve(L=3.0, c=2.0):
    return 0.0


def check(L=3.0, c=2.0):
    def x(n):
        return L + c * (-1) ** n / n

    n = 10 ** 9
    return round(x(n) - x(n + 1), 6)
