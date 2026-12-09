"""ข้อ 4 — Σ (c + bⁿ)/5ⁿ (c = 2, b = 3): two geometric series, c·(1/5)/(1 − 1/5) + (b/5)/(1 − b/5) = 1/2 + 3/2 = 2: ลู่เข้า.

The answer is ("converges", 2). ``check`` adds 200 terms.
"""

PARAMS = {"c": 2.0, "b": 3.0}
ANSWER = ("converges", 2.0)
VARIANTS = [{"c": 0.0}, {"b": 1.0}, {"c": 4.0, "b": 4.0}]
TOL = 1e-9


def solve(c=2.0, b=3.0):
    return ("converges", c / 4 + (b / 5) / (1 - b / 5))


def check(c=2.0, b=3.0):
    return ("converges", sum((c + b ** n) / 5 ** n for n in range(1, 201)))
