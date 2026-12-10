"""ข้อ 20 — ∫_{−a}^{a} |x³| dx (a = 2) = a⁴/2 = 8. The check splits at 0.

``check`` integrates numerically with Gauss–Legendre.
"""


from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0}
ANSWER = 8.0
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]


def solve(a=2.0):
    return a ** 4 / 2


def check(a=2.0):
    return gauss(lambda x: abs(x ** 3), -a, 0.0) + gauss(lambda x: abs(x ** 3), 0.0, a)
