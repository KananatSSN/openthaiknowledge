"""ข้อ 39 — −3, −½, ⅓, 2, −3, …: the period is 4, so b₁₀₀₀ = b₄ = 2.

``n`` and ``b1`` are the 1000 and −3. ``check`` steps all the way."""
from fractions import Fraction

PARAMS = {'n': 1000, 'b1': -3}
ANSWER = 2
VARIANTS = [{'n': 2553}, {'n': 2}, {'n': 3, 'b1': 5}]


def solve(n, b1):
    b = Fraction(b1)
    return (b, (1 + b) / (1 - b), -1 / b, (b - 1) / (b + 1))[(n - 1) % 4]


def check(n, b1):
    b = Fraction(b1)
    for _ in range(n - 1):
        b = (1 + b) / (1 - b)
    return b
