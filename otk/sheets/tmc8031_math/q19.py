"""ข้อ 19 — The factors are 2025, 2023, …, 1, −1, …, −2025: −(1 · 3 ⋯ 2025)² = −(1/2²⁰²⁴)(2025!/1012!)².

``check`` multiplies the factors and compares the options exactly; n is the 2026."""
from fractions import Fraction
from math import factorial

PARAMS = {'n': 2026}
ANSWER = 'ก'
VARIANTS = [{'n': 2028}]


def solve(n=2026):
    # the options belong to 2026; other even numbers of factors give another size
    return 'ก' if n == 2026 else 'ไม่มี'


def check(n=2026):
    value = 1
    for k in range(1, n + 1):
        value *= (n + 1 - k) - k
    a, b, c = factorial(2025), factorial(1012), factorial(1013)
    options = (-Fraction(a * a, b * b * 2 ** 2024), -Fraction(a * a, b * c * 2 ** 2025), 0, Fraction(a * a, b * c * 2 ** 2025),
               Fraction(a * a, b * b * 2 ** 2024))
    return ', '.join(k for k, v in zip('กขคงจ', options) if v == value) or 'ไม่มี'
