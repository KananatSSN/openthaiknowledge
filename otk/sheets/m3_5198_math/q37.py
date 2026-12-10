"""ข้อ 37 — each pyramid is (1/3)(5·4)(9) = 60 cm³; four weigh 240·100 g = 24 kg (option 2).

The answer is the mass in kg. ``check`` sums slices."""

from fractions import Fraction

PARAMS = {'a': 5, 'b': 4, 'h': 9, 'n': 4, 'g': 100}
ANSWER = 24
VARIANTS = [{'n': 5}, {'h': 6}, {'a': 6, 'b': 3, 'h': 10, 'g': 50}]
TOL = 1e-6


def solve(a=5, b=4, h=9, n=4, g=100):
    v = Fraction(a * b * h, 3) * n * g / 1000
    return int(v) if v.denominator == 1 else float(v)


def check(a=5, b=4, h=9, n=4, g=100):
    N = 100000
    vol = sum(a * b * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N))
    v = vol * n * g / 1000
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
