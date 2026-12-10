"""ข้อ 4 — อนุกรมกำลังรอบ 0 ของ y″ + 2xy′ + 2y = 0 ถึง x⁶: a_{n+2} = −2a_n/(n + 2), so
y = a₀(1 − x² + x⁴/2 − x⁶/6) + a₁(x − 2x³/3 + 4x⁵/15) + ⋯.

The answer is the coefficients a₀…a₆ of the two basis series. Solver and check are in buu73255 ``_series``.
"""

from otk.sheets.buu73255_math import _series

PARAMS = {"p": (0.0, 2.0), "q": (2.0,)}
ANSWER = ((1.0, 0.0, -1.0, 0.0, 0.5, 0.0, -1 / 6), (0.0, 1.0, 0.0, -2 / 3, 0.0, 4 / 15, 0.0))
VARIANTS = [{"q": (1.0,)}, {"p": (0.0, 1.0)}, {"p": (1.0, 2.0), "q": (0.0, 1.0)}]
TOL = 1e-6


def solve(p=(0.0, 2.0), q=(2.0,)):
    return _series.coefficients(p, q)


def check(p=(0.0, 2.0), q=(2.0,)):
    return _series.coefficients_numeric(p, q)
