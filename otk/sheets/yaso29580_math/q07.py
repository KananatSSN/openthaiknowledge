"""ข้อ 1.7 — (x³ + 8)/(x² − 2x + 4) = x + 2, (x⁴ − 5x² + 4)/(x² − 4) = x² − 1 and (x³ − 3x)/x = x² − 3, so the sum is x + 4.

Generalised as (x³ + k³)/(x² − kx + k²) + (x⁴ − (p + q)x² + pq)/(x² − p) − (x³ − rx)/x with k = 2, p = 4, q = 1, r = 3. The answer is
(slope, intercept). ``check`` evaluates at two points."""

from fractions import Fraction

PARAMS = {'k': 2, 'p': 4, 'q': 1, 'r': 3}
ANSWER = (1, 4)
VARIANTS = [{'k': 3}, {'q': 2}, {'p': 9, 'r': 5}]


def solve(k=2, p=4, q=1, r=3):
    return (1, k - q + r)


def check(k=2, p=4, q=1, r=3):
    def f(x):
        x = Fraction(x)
        return ((x ** 3 + k ** 3) / (x * x - k * x + k * k) + (x ** 4 - (p + q) * x * x + p * q) / (x * x - p)
                - (x ** 3 - r * x) / x)
    a, b = Fraction(7, 3), Fraction(11, 2)
    m = (f(b) - f(a)) / (b - a)
    c = f(a) - m * a
    assert f(Fraction(13, 5)) == m * Fraction(13, 5) + c
    return tuple(int(z) if z.denominator == 1 else float(z) for z in (m, c))
