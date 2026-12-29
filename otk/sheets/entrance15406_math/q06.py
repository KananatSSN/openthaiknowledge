"""ข้อ 6 — (16 · 2²ⁿ − 6 · 2²ⁿ)/(10 · 2²ⁿ) = 1.

``check`` tests n = 1 to 6 with fractions."""
from fractions import Fraction as F

PARAMS = {'c': 24}
ANSWER = 1
VARIANTS = [{'c': 4}]


def solve(c=24):
    return F(16 - F(c, 4), 10)


def check(c=24):
    v = {F(2 * 2 ** (2 * n + 3) - c * 2 ** (2 * (n - 1)), 10 * (2 ** n) ** 2) for n in range(1, 7)}
    return v.pop() if len(v) == 1 else None
