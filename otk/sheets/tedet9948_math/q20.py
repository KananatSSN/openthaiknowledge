"""ข้อ 20 — The lowest totals are 25, 28 and 31.

``check`` takes the smallest total three times; w is the weight 20 of the theory."""
from fractions import Fraction

PARAMS = {'w': 20}
ANSWER = 28
VARIANTS = [{'w': 40}]


def solve(w=20):
    dots = ((25, 25), (25, 35), (30, 45), (35, 30), (35, 35), (35, 40), (40, 25), (40, 30), (40, 35), (40, 45), (45, 35), (45, 40), (45, 50), (50, 45), (50, 50))
    low = sorted(w * x + (100 - w) * y for x, y in dots)[:len(dots) // 5]
    return Fraction(sum(low), 100 * len(low))


def check(w=20):
    dots = ((25, 25), (25, 35), (30, 45), (35, 30), (35, 35), (35, 40), (40, 25), (40, 30), (40, 35), (40, 45), (45, 35), (45, 40), (45, 50), (50, 45), (50, 50))
    left, total = list(dots), Fraction(0)
    for _ in range(3):
        p = min(left, key=lambda d: (Fraction(w, 100) * d[0] + Fraction(100 - w, 100) * d[1], d))
        left.remove(p)
        total += Fraction(w * p[0] + (100 - w) * p[1], 100)
    return total / 3

