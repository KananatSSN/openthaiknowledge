"""ข้อ 17 — 3g − 4 = x + 1 gives g = (x + 5)/3, so g⁻¹ = 3x − 5.

``check`` sends each option's value back through f ∘ g."""
from fractions import Fraction as F

PARAMS = {'k': 1}
ANSWER = '4'
VARIANTS = [{'k': -9}]                          # (f ∘ g)(x) = x + k


def solve(k=1):
    return {-5: '4', 5: '3'}.get(-4 - k, 'ไม่มี')


def check(k=1):
    options = (lambda x: (x - 5) / F(3), lambda x: (x + 5) / F(3), lambda x: 3 * x + 5, lambda x: 3 * x - 5)
    # g(y) = x means f(x) = y + k
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(3 * x - 4 == o(x) + k for x in (F(-2), F(0), F(7))))
