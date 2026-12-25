"""ข้อ 34 — i − (2 − i)/5 = (−2 + 6i)/5, so z = (−1 − 3i)/4. 16z² = −8 + 6i and −8z = 2 + 6i: the sum with 3 − 8i is −3 + 4i, modulus 5.

``tail`` is the 3 − 8i. ``check`` keeps real and imaginary parts as fractions."""
import math
from fractions import Fraction

PARAMS = {'tail': (3, -8)}
ANSWER = 5
VARIANTS = [{'tail': (6, -12)}, {'tail': (11, -4)}, {'tail': (0, 0)}]


def solve(tail):
    z = 1 / (1j - 1 / (1j + 2))
    return abs(16 * z * z - 8 * z + complex(*tail))


def check(tail):
    def inv(z):
        n = z[0] ** 2 + z[1] ** 2
        return Fraction(z[0]) / n, Fraction(-z[1]) / n
    u = inv((2, 1))
    x, y = inv((-u[0], 1 - u[1]))
    re, im = 16 * (x * x - y * y) - 8 * x + tail[0], 32 * x * y - 8 * y + tail[1]
    return math.sqrt(re * re + im * im)
