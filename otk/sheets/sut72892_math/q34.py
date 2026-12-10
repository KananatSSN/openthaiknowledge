"""ข้อ 34 — ∫(5x² + 13x + 5)/(x³ + 2x² − 3x − 10) dx, with x³ + 2x² − 3x − 10 = (x − 2)(x² + 4x + 5):
3/(x − 2) + (2x + 5)/(x² + 4x + 5) integrates to 3 ln|x − 2| + ln(x² + 4x + 5) + arctan(x + 2) + C.

The answer is the coefficients of (ln|x − r|, ln(x² + βx + γ), arctan((x + β/2)/m)), m = √(γ − β²/4):
(A, B/2, (C − Bβ/2)/m) = (3, 1, 1). ``check`` fits ∫_{x₀}^t of the integrand (Gauss–Legendre) on that basis.
"""

import math

from otk.sheets._shared.calculus import gauss, project

from ._pf import decompose

PARAMS = {"num": (5.0, 13.0, 5.0), "r": 2.0, "beta": 4.0, "gamma": 5.0}
ANSWER = (3.0, 1.0, 1.0)
VARIANTS = [{"num": (1.0, 0.0, 1.0)}, {"r": -1.0}, {"num": (2.0, 3.0, 4.0), "beta": 0.0, "gamma": 1.0}]
TOL = 1e-7


def solve(num=(5.0, 13.0, 5.0), r=2.0, beta=4.0, gamma=5.0):
    a, b, c = decompose(num, r, beta, gamma)
    m = math.sqrt(gamma - beta * beta / 4)
    return (a, b / 2, (c - b * beta / 2) / m)


def check(num=(5.0, 13.0, 5.0), r=2.0, beta=4.0, gamma=5.0):
    m = math.sqrt(gamma - beta * beta / 4)

    def integrand(x):
        return (num[0] * x * x + num[1] * x + num[2]) / ((x - r) * (x * x + beta * x + gamma))

    x0 = r + 1.0
    ts = [x0 + 0.4 * j for j in range(1, 9)]
    basis = [lambda x: math.log(abs(x - r)), lambda x: math.log(x * x + beta * x + gamma),
             lambda x: math.atan((x + beta / 2) / m)]
    vals = [gauss(integrand, x0, t) for t in ts]
    return project(ts, vals, [lambda t, f=f: f(t) - f(x0) for f in basis])
