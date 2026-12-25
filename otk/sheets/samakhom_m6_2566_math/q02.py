"""ข้อ 2 — 4x − 4 = ½(x² − 4x + 12) gives x² − 12x + 20 = 0, x = 2 and 10: 104.

``cos`` is the cosine of the angle. ``solve`` uses the sum and product of the roots; ``check`` measures angles."""
import math
from fractions import Fraction

PARAMS = {'cos': Fraction(1, 2)}
ANSWER = 104
VARIANTS = [{'cos': Fraction(1, 3)}, {'cos': Fraction(3, 4)}, {'cos': Fraction(1, 5)}]


def solve(cos):
    s, p = (4 + 4 * cos) / cos, (4 + 12 * cos) / cos
    return s * s - 2 * p


def check(cos):
    def g(x):
        u, v = (2, 2, x - 2), (2, x - 2, 2)
        return sum(a * b for a, b in zip(u, v)) / (math.hypot(*u) * math.hypot(*v)) - float(cos)
    xs = [-50.0037 + k / 20 for k in range(3000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a * a
    return total
