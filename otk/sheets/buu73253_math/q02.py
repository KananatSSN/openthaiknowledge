"""ข้อ 2 — อนุกรมกำลังรอบ 0 ของ (1 − x)y″ + xy′ − y = 0 ถึง x⁴: (n + 2)(n + 1)a_{n+2} = n(n + 1)a_{n+1} − (n − 1)a_n, so
y = a₀(1 + x²/2 + x³/6 + x⁴/24 + ⋯) + a₁x.

The answer is the coefficients a₀…a₄ of the two basis series. Solver and check are in buu73255 ``_series`` (with the
leading coefficient 1 − x).
"""

from otk.sheets.buu73255_math import _series

PARAMS = {"lead": (1.0, -1.0), "p": (0.0, 1.0), "q": (-1.0,)}
ANSWER = ((1.0, 0.0, 0.5, 1 / 6, 1 / 24), (0.0, 1.0, 0.0, 0.0, 0.0))
VARIANTS = [{"q": (1.0,)}, {"lead": (1.0, 1.0)}, {"lead": (2.0, -1.0), "p": (1.0, 1.0)}]
TOL = 1e-6


def solve(lead=(1.0, -1.0), p=(0.0, 1.0), q=(-1.0,)):
    return _series.coefficients(p, q, 4, lead)


def check(lead=(1.0, -1.0), p=(0.0, 1.0), q=(-1.0,)):
    return _series.coefficients_numeric(p, q, 4, lead)
