"""ข้อ 47 — x − 4y = 2 and 2x + y = 4 give x = 2, y = 0, so |x + y| = 2, in (1.5, 2].

0.3x − 1.2y = p, 10x + 5y = q; the answer is |x + y|. ``check`` uses Cramer's rule."""
from fractions import Fraction

PARAMS = {'p': Fraction(3, 5), 'q': 20}
ANSWER = 2
VARIANTS = [{'q': 65}, {'p': Fraction(3, 10)}, {'p': Fraction(-9, 5), 'q': -30}]


def solve(p=Fraction(3, 5), q=20):
    u, v = p / Fraction(3, 10), Fraction(q, 5)
    x = (u + 4 * v) / 9
    return abs(x + v - 2 * x)


def check(p=Fraction(3, 5), q=20):
    a, b = Fraction(3, 10), Fraction(-6, 5)
    det = a * 5 - b * 10
    return abs((p * 5 - b * q) / det + (a * q - 10 * p) / det)
