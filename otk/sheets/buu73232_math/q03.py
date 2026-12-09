"""ข้อ 3 — ∫(x² + 1)/(x³ + 3x)ⁿ dx (n = 4): u = x³ + 3x, du = 3(x² + 1)dx, so −1/(3(n − 1)u^{n−1}) = −1/(9(x³ + 3x)³) + C; basis (u^{1−n},).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.7, 1.5]
(buu73214 ``_anti``).
"""


from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 4}
ANSWER = (-1 / 9,)
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 6}]
TOL = 1e-7


def solve(n=4):
    return (-1 / (3 * (n - 1)),)


def check(n=4):
    basis = [lambda x: (x ** 3 + 3 * x) ** (1 - n)]
    return fit(lambda x: (x * x + 1) / (x ** 3 + 3 * x) ** n, basis, 1.0, sample(0.7, 1.5, 16))
