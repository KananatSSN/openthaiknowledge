"""ข้อ 2 — ∫₀⁴ |a x − b| dx (a = 10, b = 5): the zero is x = b/a = 1/2; ∫₀^{1/2}(5 − 10x) + ∫_{1/2}^4 (10x − 5) = 5/4 + 245/4 = 125/2.

The answer is 125/2. ``check`` integrates by Gauss quadrature on each side of the zero.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 10.0, "b": 5.0}
ANSWER = 62.5
VARIANTS = [{"a": 2.0}, {"b": 12.0}, {"a": 4.0, "b": 2.0}]
TOL = 1e-9


def solve(a=10.0, b=5.0):
    z = b / a
    return a * z * z / 2 + (a * 16 / 2 - b * 4) - (a * z * z / 2 - b * z)


def check(a=10.0, b=5.0):
    z = b / a
    return gauss(lambda x: abs(a * x - b), 0.0, z) + gauss(lambda x: abs(a * x - b), z, 4.0)
