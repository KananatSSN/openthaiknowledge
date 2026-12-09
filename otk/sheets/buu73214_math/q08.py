"""ข้อ 8 — ∫ (x⁶ + 2)/(x⁷ + 14x + 5)ⁿ dx (n = 6): with u = x⁷ + 14x + 5, du = 7(x⁶ + 2)dx, so the integral is
u^{1−n}/(7(1 − n)) + C = −1/(35u⁵) + C. The answer is the coefficient 1/(7(1 − n)) = −1/35 on u^{1−n}.

``check`` fits quadrature values on u^{1−n} (``_anti``).
"""

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"n": 6}
ANSWER = -1 / 35
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 4}]
TOL = 1e-8


def solve(n=6):
    return 1 / (7 * (1 - n))


def check(n=6):
    def u(x):
        return x ** 7 + 14 * x + 5

    return fit(lambda x: (x ** 6 + 2) / u(x) ** n, [lambda x: u(x) ** (1 - n)], 0.0, sample(0.1, 0.6, 10))[0]
