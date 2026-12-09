"""ข้อ 1 — (21 − 14 + 57 × [10 + 4 × {38 ÷ 19 − (14 ÷ 7)} − 3 × 2]) / 47 = (7 + 57·4)/47 = 5.

The answer is the value. ``solve`` evaluates with integers; ``check`` with exact fractions written out step by step."""

from fractions import Fraction

PARAMS = {'k': 57}
ANSWER = 5
VARIANTS = [{'k': 10}, {'k': 104}, {'k': 0}]


def solve(k=57):
    return (21 - 14 + k * (10 + 4 * (38 // 19 - 14 // 7) - 3 * 2)) / 47


def check(k=57):
    inner = Fraction(38, 19) - Fraction(14, 7)
    br = 10 + 4 * inner - 3 * 2
    return float((Fraction(21) - 14 + k * br) / 47)
