"""ข้อ 8 — ∫cos³x sinⁿx dx (n = 2022): u = sin x, ∫(1 − u²)uⁿdu = sin^{n+1}x/(n + 1) − sin^{n+3}x/(n + 3) + C.

The answer is the coefficients on (sin^{n+1}x, sin^{n+3}x) = (1/2023, −1/2025). With n this large the powers are negligible
except near x = π/2, so ``check`` solves for the two coefficients from the integrand and numeric derivatives of the basis
at x = 1.45, 1.5 (buu73217 ``_num.deriv``), compared on the ratio to the integrand.
"""

import math

import numpy as np

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 2022}
ANSWER = (1 / 2023, -1 / 2025)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 100}]
TOL = 1e-6


def solve(n=2022):
    return (1 / (n + 1), -1 / (n + 3))


def check(n=2022):
    xs = (1.45, 1.5)
    rows = [[deriv(lambda t: math.sin(t) ** (n + 1), x, 1e-4), deriv(lambda t: math.sin(t) ** (n + 3), x, 1e-4)] for x in xs]
    rhs = [math.cos(x) ** 3 * math.sin(x) ** n for x in xs]
    return tuple(float(v) for v in np.linalg.solve(np.array(rows), np.array(rhs)))
