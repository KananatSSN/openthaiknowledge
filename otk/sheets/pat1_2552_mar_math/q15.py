"""ข้อ 15 — (y − 2)² = −4(x − 1): the vertex is (1, 2) and the directrix x = 2. The line y = 2x meets it at (2, 4): 6.

``m`` is the 4 of 4y. ``check`` finds the vertex and the focal length from points of the curve."""
from fractions import Fraction

PARAMS = {'m': 4}
ANSWER = 6
VARIANTS = [{'m': 8}, {'m': 2}, {'m': -4}]


def solve(m):
    k = Fraction(m, 2)
    a = k * k / 4 + 1
    return a + a * 4 / k


def check(m):
    x = lambda y: (m * y - y * y) / 4
    k = max((Fraction(n, 2) for n in range(-40, 41)), key=x)
    h = x(k)
    c = 9 / (4 * (h - x(k + 3)))                          # (y − k)² = 4c(h − x)
    return (h + c) * (1 + k / h)
