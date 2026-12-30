"""ข้อ 13 — 1.64 · 1.8 = 2.952.

``check`` multiplies whole numbers; s is the 164 hundredths."""
from fractions import Fraction

PARAMS = {'s': 164}
ANSWER = 16
VARIANTS = [{'s': 125}]


def solve(s=164):
    area = Fraction(s, 100) * Fraction(15, 10) * Fraction(12, 10)
    return sum(map(int, str(round((area - int(area)) * 10 ** 6))))


def check(s=164):
    return sum(int(c) for c in f'{s * 15 * 12:05d}'[-4:])

