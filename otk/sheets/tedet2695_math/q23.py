"""ข้อ 23 — 14, 12.5 and 10.5 cm.

``check`` cuts the ribbon game by game; r is its length."""
from fractions import Fraction

PARAMS = {'r': 32}
ANSWER = 37
VARIANTS = [{'r': 64}]


def solve(r=32):
    a, b, c = Fraction(1, 4), Fraction(3, 16), Fraction(9, 64)       # shares of the three games
    return 2 * r * (a + b + c)


def check(r=32):
    total = 0
    for lost in range(3):
        left = Fraction(r)
        for game in range(3):
            piece = left / 4
            left -= piece
            if game != lost:
                total += piece
    return total

