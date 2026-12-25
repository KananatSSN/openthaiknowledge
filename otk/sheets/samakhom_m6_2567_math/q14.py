"""ข้อ 14 — 45 customers on average, each buying with the chance 0.02 + 0.03 + 0.03 = 0.08: 3.6 umbrellas, 360 baht.

``weather`` holds the chances of rain, cloud and sun in percent. ``check`` adds over all cases with the binomial formula."""
from fractions import Fraction
from math import comb

PARAMS = {'weather': (10, 60, 30)}
ANSWER = 360
VARIANTS = [{'weather': (50, 30, 20)}, {'weather': (0, 100, 0)}, {'weather': (20, 20, 60)}]
BUY = (Fraction(1, 5), Fraction(1, 20), Fraction(1, 10))


def solve(weather):
    return 100 * 45 * sum(Fraction(w, 100) * p for w, p in zip(weather, BUY))


def check(weather):
    total = 0
    for w, p in zip(weather, BUY):
        a, b = p.numerator, p.denominator
        for n in range(40, 51):
            sold = sum(k * comb(n, k) * a ** k * (b - a) ** (n - k) for k in range(n + 1))
            total += Fraction(w, 100) * Fraction(sold, b ** n) / 11
    return 100 * total
