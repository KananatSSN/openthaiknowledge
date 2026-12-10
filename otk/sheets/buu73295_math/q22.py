"""ข้อ 17 (digest 22) — P(X > a) (a = 1) for the pdf (1/12)(x² + 1) on (0, 3): (1/12)∫₁³(x² + 1)dx = (1/12)(26/3 + 2) = 8/9.

The answer is the probability. ``check`` integrates the pdf by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0}
ANSWER = 8 / 9
VARIANTS = [{"a": 0.0}, {"a": 2.0}, {"a": 0.5}]
TOL = 1e-12


def solve(a=1.0):
    return ((27 / 3 + 3) - (a ** 3 / 3 + a)) / 12


def check(a=1.0):
    return gauss(lambda x: (x * x + 1) / 12, a, 3.0)
