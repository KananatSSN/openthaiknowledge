"""ข้อ 25 — inside the groups (20·9 + 30·16)/50 = 13.2, between them 0.4·0.6·10² = 24: 37.2.

``v`` and ``w`` are the variances and ``d`` the 10. ``check`` builds the data."""
from fractions import Fraction

PARAMS = {'v': 9, 'w': 16, 'd': 10}
ANSWER = Fraction(186, 5)
VARIANTS = [{'d': 0}, {'v': 4, 'w': 1}, {'d': 5}]


def solve(v, w, d):
    return Fraction(20 * v + 30 * w, 50) + Fraction(20 * 30 * d * d, 2500)


def check(v, w, d):
    data = [s * v ** 0.5 for s in (1, -1)] * 10 + [d + s * w ** 0.5 for s in (1, -1)] * 15
    m = sum(data) / 50
    return sum((x - m) ** 2 for x in data) / 50
