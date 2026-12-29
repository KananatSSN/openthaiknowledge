"""ข้อ 14 — (x − 1)²/24 + y²/8 = 1, foci (5, 0) and (−3, 0): PF = √6 and 3√6, FF = 8, so cos = (6 + 54 − 64)/36.

``x`` is the abscissa of P. ``check`` uses the dot product of the two arrows from P."""
from math import sqrt

PARAMS = {'a2': 24, 'b2': 8, 'x': 4}
ANSWER = -1 / 9
VARIANTS = [{'x': 1}, {'x': 5}]


def solve(a2=24, b2=8, x=4):
    # PF = a ± ex; law of cosines
    a, c = sqrt(a2), sqrt(a2 - b2)
    d1, d2 = a - c / a * (x - 1), a + c / a * (x - 1)
    return (d1 * d1 + d2 * d2 - 4 * c * c) / (2 * d1 * d2)


def check(a2=24, b2=8, x=4):
    y = sqrt((a2 - (x - 1) ** 2) * b2 / a2)
    c = sqrt(a2 - b2)
    u, v = (1 + c - x, -y), (1 - c - x, -y)
    return (u[0] * v[0] + u[1] * v[1]) / sqrt((u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2))
