"""ข้อ 116 — Σn(n + 1)xⁿ = 2x/(1 − x)³ at x = 1/3 is (2/3)/(8/27) = 9/4.

``check`` adds the terms; b is the base 3."""
PARAMS = {'b': 3}
ANSWER = 9 / 4
VARIANTS = [{'b': 2}]


def solve(b=3):
    return 2 * b * b / (b - 1) ** 3


def check(b=3):
    return sum(n * (n + 1) / b ** n for n in range(1, 200))
