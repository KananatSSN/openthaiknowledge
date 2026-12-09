"""ข้อ 30 — Σ (8n − 4)² x^(n−1) with x = 1/5: Σn²x^(n−1) = (1 + x)/(1 − x)³, Σnx^(n−1) = 1/(1 − x)², Σx^(n−1) = 1/(1 − x) give
64·(375/128) − 64·(25/16) + 16·(5/4) = 70.

The answer is the sum. ``check`` adds 400 terms exactly."""

from fractions import Fraction

PARAMS = {'a': 8, 'b': 4, 'r': 5}
ANSWER = 70
VARIANTS = [{'r': 3}, {'a': 2, 'b': 1}, {'b': 0}]


def solve(a=8, b=4, r=5):
    x = Fraction(1, r)
    s0, s1, s2 = 1 / (1 - x), 1 / (1 - x) ** 2, (1 + x) / (1 - x) ** 3
    v = a * a * s2 - 2 * a * b * s1 + b * b * s0
    return int(v) if v.denominator == 1 else float(v)


def check(a=8, b=4, r=5):
    s = sum(Fraction((a * n - b) ** 2, r ** (n - 1)) for n in range(1, 400))
    v = float(s)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
