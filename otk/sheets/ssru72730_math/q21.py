"""ข้อ 6.2 (digest 21) — 1/x about a = 2: Σ(−1)ⁿ(x − a)ⁿ/a^{n+1} = 1/2 − (x − 2)/4 + (x − 2)²/8 − ….

The answer is the first four coefficients. ``check`` takes them by the Cauchy integral (buu73246 ``_conv.taylor``).
"""

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"a": 2.0}
ANSWER = (0.5, -0.25, 0.125, -0.0625)
VARIANTS = [{"a": 1.0}, {"a": -3.0}, {"a": 0.5}]
TOL = 1e-10


def solve(a=2.0):
    return tuple((-1) ** n / a ** (n + 1) for n in range(4))


def check(a=2.0):
    return taylor(lambda z: 1 / z, a, 4, rho=abs(a) / 2)
