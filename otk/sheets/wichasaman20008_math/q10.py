"""ข้อ 10 — on [0, 2], |x − 2| = 2 − x: ∫₀² 6x(2 − x) dx = 6(4 − 8/3) = 8.

∫ k·x|x − c| dx from lo to hi. ``solve`` splits at c and uses antiderivatives; ``check`` uses Simpson's rule."""
from fractions import Fraction

PARAMS = {'k': 6, 'c': 2, 'lo': 0, 'hi': 2}
ANSWER = 8
TOL = 1e-6
VARIANTS = [{'hi': 3}, {'k': 3, 'c': 1, 'lo': -1, 'hi': 1}, {'k': 1, 'c': 3, 'hi': 3}]


def solve(k=6, c=2, lo=0, hi=2):
    G = lambda x: Fraction(x) ** 3 / 3 - Fraction(c) * Fraction(x) ** 2 / 2       # ∫ x(x − c)
    total = Fraction(0)
    for a, b, sign in ((lo, min(hi, c), -1), (max(lo, c), hi, 1)):
        if a < b:
            total += sign * (G(b) - G(a))
    return k * total


def check(k=6, c=2, lo=0, hi=2):
    n = 200000
    h = (hi - lo) / n
    f = lambda x: k * x * abs(x - c)
    s = f(lo) + f(hi) + sum((4 if i % 2 else 2) * f(lo + i * h) for i in range(1, n))
    return s * h / 3
