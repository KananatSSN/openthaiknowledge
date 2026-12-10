"""ข้อ 1.28 — the tub holds π × 12² × 18 = 2592π cm³ and each cup gets a whole ball of radius 3 (36π): 72 cups.

The answer is the cups. Each cup gets a whole ball (a half ball gives 144, not a choice). ``check`` integrates the ball's slices."""

from fractions import Fraction

PARAMS = {'d': 24, 'h': 18, 'scoop': 6}
ANSWER = 72
VARIANTS = [{'h': 9}, {'scoop': 4}, {'d': 12, 'h': 12}]


def solve(d=24, h=18, scoop=6):
    v = Fraction(d * d * h, 4) / (Fraction(4, 3) * Fraction(scoop, 2) ** 3)
    return int(v) if v.denominator == 1 else float(v)


def check(d=24, h=18, scoop=6):
    import math
    r = scoop / 2
    n = 20000
    ball = sum(math.pi * (r * r - (-r + (i + 0.5) * 2 * r / n) ** 2) for i in range(n)) * 2 * r / n
    v = math.pi * (d / 2) ** 2 * h / ball
    return int(round(v)) if abs(v - round(v)) < 1e-3 else v
