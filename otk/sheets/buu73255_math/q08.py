"""ข้อ 8 — อนุกรมกำลังรอบ 0 ของ y″ + (x² + x)y = 0 ถึง x⁶: (n + 2)(n + 1)a_{n+2} = −a_{n−1} − a_{n−2}, so
y = a₀(1 − x³/6 − x⁴/12 + x⁶/180) + a₁(x − x⁴/12 − x⁵/20) + ⋯.

The answer is the coefficients a₀…a₆ of the two basis series. Solver and check are in ``_series``.
"""

from . import _series

PARAMS = {"p": (), "q": (0.0, 1.0, 1.0)}
ANSWER = ((1.0, 0.0, 0.0, -1 / 6, -1 / 12, 0.0, 1 / 180), (0.0, 1.0, 0.0, 0.0, -1 / 12, -1 / 20, 0.0))
VARIANTS = [{"q": (1.0, 1.0)}, {"p": (0.0, 1.0)}, {"q": (0.0, 0.0, 2.0), "p": (1.0,)}]
TOL = 1e-6


def solve(p=(), q=(0.0, 1.0, 1.0)):
    return _series.coefficients(p, q)


def check(p=(), q=(0.0, 1.0, 1.0)):
    return _series.coefficients_numeric(p, q)
