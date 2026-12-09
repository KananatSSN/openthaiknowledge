"""ข้อ 6 — ∫((√x + 2)/x + 9ˣ − 7 cos x + 2 sec x tan x)dx = 2√x + 2 ln|x| + 9ˣ/ln 9 − 7 sin x + 2 sec x + C.

The answer is the coefficients on (√x, ln x, bˣ, sin x, sec x): (2, 2, 1/ln 9, −7, 2). ``check`` fits quadrature values
(``_anti``) on x ∈ [0.5, 1.4].
"""

import math

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"k": 2.0, "b": 9.0, "m": 7.0, "n": 2.0}
ANSWER = (2.0, 2.0, 1 / math.log(9), -7.0, 2.0)
VARIANTS = [{"k": 5.0}, {"b": 2.0}, {"m": -1.0, "n": 0.5}]
TOL = 1e-7


def solve(k=2.0, b=9.0, m=7.0, n=2.0):
    return (2.0, k, 1 / math.log(b), -m, n)


def check(k=2.0, b=9.0, m=7.0, n=2.0):
    def integrand(x):
        return (math.sqrt(x) + k) / x + b ** x - m * math.cos(x) + n * math.tan(x) / math.cos(x)

    basis = [math.sqrt, math.log, lambda x: b ** x, math.sin, lambda x: 1 / math.cos(x)]
    return fit(integrand, basis, 0.5, sample(0.6, 1.4, 12))
