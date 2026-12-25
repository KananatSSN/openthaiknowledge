"""ข้อ 40 — doubling keeps standard scores: ข had 68 + 3 = 71 before. 0.4b = 3 gives b = 7.5, a = 68 − 11.25 = 56.75;
a + b = 64.25.

``check`` bisects for b using the doubled scores."""
from fractions import Fraction

PARAMS = {'score': 68, 'z1': Fraction(3, 2), 'gap': 6, 'z2': Fraction(19, 10)}
ANSWER = Fraction(257, 4)
VARIANTS = [{'gap': 8}, {'z1': 1, 'z2': 2}, {'score': 40, 'z1': Fraction(-1, 2), 'z2': Fraction(1, 2)}]


def solve(score, z1, gap, z2):
    b = Fraction(gap, 2) / (z2 - z1)
    return score - z1 * b + b


def check(score, z1, gap, z2):
    lo, hi = 1e-9, 1e4
    for _ in range(100):
        b = (lo + hi) / 2
        a = score - z1 * b
        lo, hi = (b, hi) if (2 * score + gap - 2 * a) / (2 * b) > z2 else (lo, b)
    return score - z1 * lo + lo
