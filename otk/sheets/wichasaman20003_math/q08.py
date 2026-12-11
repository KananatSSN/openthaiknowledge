"""ข้อ 8 — over x² − 4: 2(x + 2) + (x − 2) − 8 = 3x − 6, so the expression is 3/(x + 2) → 3/4.

The answer is lim_(x→h) (p/(x − h) + q/(x + h) − r/(x² − h²)), which exists exactly when the numerator
vanishes at h. ``check`` evaluates near h from both sides."""

from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'r': 8, 'h': 2}
ANSWER = Fraction(3, 4)
TOL = 1e-6
VARIANTS = [{'p': 3, 'r': 12}, {'h': 3, 'p': 1, 'q': 2, 'r': 6}, {'h': 1, 'p': 5, 'q': 3, 'r': 10}]


def solve(p=2, q=1, r=8, h=2):
    # numerator p(x + h) + q(x − h) − r = (p + q)(x − h) when 2ph = r
    assert p * 2 * h == r
    return Fraction(p + q, 2 * h)


def check(p=2, q=1, r=8, h=2):
    g = lambda x: p / (x - h) + q / (x + h) - r / (x * x - h * h)
    e = Fraction(1, 10 ** 8)                          # exact arithmetic: no cancellation error
    a, b = g(h - e), g(h + e)
    assert abs(a - b) < 1e-6
    return float((a + b) / 2)
