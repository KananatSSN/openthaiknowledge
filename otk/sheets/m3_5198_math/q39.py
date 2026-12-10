"""ข้อ 39 — each cake is (1/3)·16·3 = 16 cm³; 150 cakes take 2400·3/4 = 1800 cm³ = 1.8 L of flour (option 3).

The answer is litres for side s, height h, count n and flour share f. ``check`` sums slices."""

from fractions import Fraction

PARAMS = {'s': 4, 'h': 3, 'n': 150, 'f': '3/4'}
ANSWER = 1.8
VARIANTS = [{'n': 250}, {'s': 6}, {'h': 6, 'f': '1/2'}]
TOL = 1e-6


def solve(s=4, h=3, n=150, f='3/4'):
    v = Fraction(s * s * h, 3) * n * Fraction(f) / 1000
    return int(v) if v.denominator == 1 else float(v)


def check(s=4, h=3, n=150, f='3/4'):
    N = 100000
    vol = sum(s * s * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N))
    return vol * n * float(Fraction(f)) / 1000
