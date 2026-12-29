"""ข้อ 25 — Before dose 8 the amount is R₇, a geometric sum of 7 terms: 5e⁻ᵏ(1 − e⁻⁷ᵏ)/(1 − e⁻ᵏ).

The answer is worked out at e⁻ᵏ = 1/2. ``check`` follows the doses one by one."""
from fractions import Fraction

PARAMS = {'dose': 5, 'before': 8, 'left': (1, 2)}
ANSWER = 5 * (1 - Fraction(1, 128))
VARIANTS = [{'before': 6}, {'dose': 10, 'left': (1, 3)}, {'left': (3, 4)}]


def solve(dose=5, before=8, left=(1, 2)):
    q = Fraction(*left)
    return dose * q * (1 - q ** (before - 1)) / (1 - q)


def check(dose=5, before=8, left=(1, 2)):
    body = Fraction(0)
    for _ in range(before - 1):                  # take a dose, then wait until the next one
        body = (body + dose) * Fraction(*left)
    return body
