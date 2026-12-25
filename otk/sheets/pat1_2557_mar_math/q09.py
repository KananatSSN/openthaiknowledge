"""ข้อ 9 — the asymptotes y = ±(x − 1) meet y = 2x at (−1, −2) and (1/3, 2/3), midpoint (−1/3, −2/3). The directrix is y = 0:
(x + 1/3)² + (y + 2/3)² = y², or 9x² + 6x + 12y + 5 = 0.

The hyperbola is x² − y² − 2hx = 0 and the line y = mx. The answer is (D, E, F) of x² + Dx + Ey + F = 0. ``check`` gets the
midpoint from the sum of the roots and fits the curve to three of its points."""
from fractions import Fraction

PARAMS = {'h': 1, 'm': 2}
ANSWER = (Fraction(2, 3), Fraction(4, 3), Fraction(5, 9))
VARIANTS = [{'m': 3}, {'h': 4}, {'h': 3, 'm': 5}]


def solve(h, m):
    xs = Fraction(-h, m - 1), Fraction(h, m + 1)
    u = sum(xs) / 2
    v = m * u
    return -2 * u, -2 * v, u * u + v * v


def check(h, m):
    # (mx)² = (x − h)²: (m² − 1)x² + 2hx − h² = 0
    u = Fraction(-2 * h, m * m - 1) / 2
    v = m * u

    def y_at(x):                                         # equal distances to (u, v) and to y = 0; linear in y
        g = lambda y: (x - u) ** 2 + (y - v) ** 2 - y * y
        return -g(0) / (g(1) - g(0))
    y0, y1, y2 = y_at(0), y_at(1), y_at(-1)
    E = Fraction(-2) / (y1 + y2 - 2 * y0)
    F = -E * y0
    return -1 - E * y1 - F, E, F
