"""ข้อ 17 — L{xⁿe^{ax}} (n = 3, a = 1) = n!/(s − a)^{n+1} = 6/(s⁴ − 4s³ + 6s² − 4s + 1).

The answer is ((n!,), binomial coefficients of (s − a)^{n+1}). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"n": 3, "a": 1.0}
ANSWER = ((6.0,), (1.0, -4.0, 6.0, -4.0, 1.0))
VARIANTS = [{"n": 2}, {"a": -1.0}, {"n": 1, "a": 2.0}]
TOL = 1e-5


def solve(n=3, a=1.0):
    den = tuple(float(math.comb(n + 1, j) * (-a) ** j) for j in range(n + 2))
    return ((float(math.factorial(n)),), den)


def check(n=3, a=1.0):
    values = [(s, laplace(lambda t: t ** n * math.exp(a * t), s, cut=(4.0, 15.0, 60.0)))
              for s in (a + 1.5 + 0.5 * j for j in range(n + 3))]
    return rational_fit(values, 0, n + 1)
