"""ข้อ 2 — ∫(x² − 2)/(2x³ − 12x + 5)ⁿ dx (n = 7): u = 2x³ − 12x + 5, du = 6(x² − 2)dx, so −1/(6(n − 1)u^{n−1}) = −1/(36u⁶) + C;
basis (u^{1−n},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.0, 0.3]
(buu73214 ``_anti``).
"""

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 7}
ANSWER = (-1 / 36,)
VARIANTS = [{"n": 2}, {"n": 4}, {"n": 3}]
TOL = 1e-7


def solve(n=7):
    return (-1 / (6 * (n - 1)),)


def check(n=7):
    basis = [lambda x: (2 * x ** 3 - 12 * x + 5) ** (1 - n)]
    return fit(lambda x: (x * x - 2) / (2 * x ** 3 - 12 * x + 5) ** n, basis, 0.0, sample(0.0, 0.3, 16))
