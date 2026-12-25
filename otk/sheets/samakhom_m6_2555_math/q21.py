"""ข้อ 21 — a chord y = mx + 1/16 has its middle at x = m/8, so y = 8x² + 1/16.

``a`` is the 4. The answer is the coefficient of x² and the constant. ``check`` cuts chords and fits the middles."""
import math
from fractions import Fraction

PARAMS = {'a': 4}
ANSWER = (8, Fraction(1, 16))
VARIANTS = [{'a': 1}, {'a': 2}, {'a': Fraction(1, 2)}]


def solve(a):
    return 2 * a, Fraction(1) / (4 * a)


def check(a):
    a = float(a)
    f = 1 / (4 * a)

    def middle(m):
        d = math.sqrt(m * m + 4 * a * f)
        x, z = (m - d) / (2 * a), (m + d) / (2 * a)
        return (x + z) / 2, (a * x * x + a * z * z) / 2
    (x, y), (u, v), (s, t) = middle(0.5), middle(2), middle(-3)
    k = (v - y) / (u * u - x * x)
    c = y - k * x * x
    assert abs(k * s * s + c - t) < 1e-9
    return k, c
