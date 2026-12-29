"""ข้อ 25 — The first area is 25x² and each next is (9 + 4)/25 of it: 25x²/(1 − 13/25) = 625x²/12.

``check`` adds many squares; the division is p : q."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2}
ANSWER = '625x²/12'
VARIANTS = [{'p': 2, 'q': 1}]


def solve(p=3, q=2):
    total = 25 / (1 - Fraction(p * p + q * q, (p + q) ** 2))
    return f'{total.numerator}x²/{total.denominator}'


def check(p=3, q=2):
    side, total = 5.0, 0
    for _ in range(300):
        total += side * side
        u, v = side * p / (p + q), side * q / (p + q)
        side = (u * u + v * v) ** 0.5
    total = Fraction(total).limit_denominator(1000)
    return f'{total.numerator}x²/{total.denominator}'
