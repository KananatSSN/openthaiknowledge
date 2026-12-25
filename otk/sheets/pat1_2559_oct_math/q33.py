"""ข้อ 33 — Σn²/3ⁿ⁻¹ = (1 + ⅓)/(1 − ⅓)³ = 9/2 and Σ1/3ⁿ⁻¹ = 3/2, so 9/2 + 3a/2 = 21/2 and a = 4.

3 is ``q``. ``check`` adds 200 terms for a = 0 and a = 1 and interpolates."""
from fractions import Fraction

PARAMS = {'q': 3, 'total': Fraction(21, 2)}
ANSWER = 4
VARIANTS = [{'total': 9}, {'q': 2, 'total': 20}, {'q': 5, 'total': 10}]


def solve(q, total):
    x = Fraction(1, q)
    return (total - (1 + x) / (1 - x) ** 3) * (1 - x)


def check(q, total):
    S = lambda a: sum((n * n + a) / q ** (n - 1) for n in range(1, 200))
    return (float(total) - S(0)) / (S(1) - S(0))
