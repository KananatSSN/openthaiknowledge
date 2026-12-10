"""ข้อ 12 — L{t⁷} = 7!/s⁸ = 5040/s⁸.

The answer is F at s = (2.0, 3.0, 4.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"n": 7}
SS = (2.0, 3.0, 4.0)
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 5}]
TOL = 1e-8


def solve(n=7):
    return tuple(math.factorial(n) / s ** (n + 1) for s in SS)


def check(n=7):
    return tuple(transform(lambda t: t ** n, s, (4.0,)) for s in SS)


ANSWER = solve()
