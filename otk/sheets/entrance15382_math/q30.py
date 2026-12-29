"""ข้อ 30 — h = 5x⁴ + 3x² − 9 and g = x⁵ + x³ − 9x − 1, so g(2) = 21.

``check`` adds the areas with a five-point rule exact for these powers."""
from fractions import Fraction as F

PARAMS = {'h1': -1, 'g0': -1}
ANSWER = 21
VARIANTS = [{'h1': 0}, {'g0': 4}]


def solve(h1=-1, g0=-1):
    return 32 + 8 + 2 * (h1 - 8) + g0


def check(h1=-1, g0=-1):
    def area(y, a, b):
        s = F(b - a, 4)
        return F(b - a, 90) * sum(w * y(a + k * s) for k, w in enumerate((7, 32, 12, 32, 7)))

    def h(x):
        return h1 + area(lambda t: 20 * t ** 3 + 6 * t, 1, x)
    return g0 + area(h, 0, 2)
