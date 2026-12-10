"""ข้อ 1.20 — each side pays 150: with b boys and 8 − b girls, 150/b − 150/(8 − b) = 20 gives b = 3: 5 girls, 2 more.

The answer is girls − boys. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'n': 8, 'price': 300, 'more': 20}
ANSWER = 2
VARIANTS = [{'more': 50}, {'n': 6, 'price': 240, 'more': 30}, {'n': 10, 'price': 480, 'more': 20}]


def solve(n=8, price=300, more=20):
    for b in range(1, n):
        g = n - b
        if Fraction(price, 2 * b) - Fraction(price, 2 * g) == more:
            return g - b
    return None


def check(n=8, price=300, more=20):
    out = [n - 2 * b for b in range(1, n) if abs(price / 2 / b - price / 2 / (n - b) - more) < 1e-9]
    return out[0] if len(out) == 1 else tuple(out)
