"""ข้อ 2 — g(f(x)) = f(x) + 5, so g(6) = 11 and f(11) = 100.

``shift`` is the constant of (g ∘ f)(x). ``check`` finds an x with f(x) = 6 to read g(6)."""
from math import sqrt

PARAMS = {'shift': 6, 'at': 6}
ANSWER = 100
VARIANTS = [{'shift': 4}, {'at': 3}]


def solve(shift=6, at=6):
    return (at + shift - 1 - 1) ** 2


def check(shift=6, at=6):
    x = 1 + sqrt(at)                    # (x − 1)² = at
    g = x * x - 2 * x + shift
    return g * g - 2 * g + 1
