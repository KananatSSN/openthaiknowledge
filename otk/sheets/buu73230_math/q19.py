"""ข้อ 19 — ∫sin³(4x)/cosⁿ(4x)dx (n = 20): u = cos 4x, −¼∫(1 − u²)u^{−n}du = u^{1−n}/(4(n − 1)) − u^{3−n}/(4(n − 3)) + C
= 1/(76cos¹⁹4x) − 1/(68cos¹⁷4x) + C; basis (sec^{n−1}4x, sec^{n−3}4x).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 0.3]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 20}
ANSWER = (1 / 76, -1 / 68)
VARIANTS = [{"n": 5}, {"n": 8}, {"n": 12}]
TOL = 1e-7


def solve(n=20):
    return (1 / (4 * (n - 1)), -1 / (4 * (n - 3)))


def check(n=20):
    basis = [lambda x: math.cos(4 * x) ** (1 - n), lambda x: math.cos(4 * x) ** (3 - n)]
    return fit(lambda x: math.sin(4 * x) ** 3 / math.cos(4 * x) ** n, basis, 0.0, sample(0.0, 0.3, 16))
