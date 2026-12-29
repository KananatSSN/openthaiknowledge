"""ข้อ 8 — The first sum telescopes to 1 + 1/2 + 1/3 − 1/2023 − 1/2024 − 1/2025, and the second gives the last three back: 11/6 = 1.83.

``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'k': 3}                               # k/(n(n + k)), then k terms 1/(n + 1)
ANSWER = 1.83
VARIANTS = [{'k': 2}]


def solve(k=3):
    return round(sum(1 / j for j in range(1, k + 1)), 2)


def check(k=3):
    s = sum(Fraction(1, n) - Fraction(1, n + k) for n in range(1, 2023))
    s += sum(Fraction(1, n + 1) for n in range(2022, 2022 + k))
    return round(float(s), 2)
