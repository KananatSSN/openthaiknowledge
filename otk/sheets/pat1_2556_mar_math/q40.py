"""ข้อ 40 — f(x) = a(x + 1)(x² − 10x + 29) with 29a = 58, a = 2: f = 2x³ − 18x² + 38x + 58. Only the odd part is left:
∫₀² (4x³ + 76x) dx = 16 + 152 = 168.

The complex root is p + qi and f(0) = ``c``. ``check`` uses Simpson's rule on the factors."""
from fractions import Fraction

PARAMS = {'root': (5, 2), 'c': 58}
ANSWER = 168
VARIANTS = [{'c': 29}, {'root': (1, 1), 'c': 4}, {'root': (0, 3), 'c': -9}]


def solve(root, c):
    p, q = root
    n = p * p + q * q
    a = Fraction(c, n)
    return a * (2 * 4 + 4 * (n - 2 * p))                 # odd part: x³ + (n − 2p)x


def check(root, c):
    p, q = root
    shape = lambda x: (x + 1) * ((x - p) ** 2 + q * q)
    a = Fraction(c) / shape(0)
    h = lambda x: a * (shape(x) - shape(-x))
    return Fraction(2, 6) * (h(0) + 4 * h(1) + h(2))
