"""ข้อ 2 — 2πr³ : (4/3)πr³ = 3 : 2. The answer is the pair.

``check`` adds thin slices of the sphere; h is the height, with the radius 4."""
from fractions import Fraction

PARAMS = {'h': 8}
ANSWER = (3, 2)
VARIANTS = [{'h': 16}]


def solve(h=8):
    x = Fraction(16 * h * 3, 4 * 64)
    return (x.numerator, x.denominator)


def check(h=8):
    n = 2000
    ball = sum(16 - (-4 + 8 * (i + 0.5) / n) ** 2 for i in range(n)) * 8 / n
    r = 16 * h / ball
    return next((p, d) for d in range(1, 10) for p in range(1, 60) if abs(p / d - r) < 1e-3)

