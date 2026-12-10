"""ข้อ 8 — (y′)² − a x y = a x² + 1 (a = 5): y = e^{ax} gives a²e^{2ax} − a x e^{ax} ≠ a x² + 1, not a solution; y = −x gives
1 + a x² = a x² + 1, a solution. The answer is (e^{ax} solves?, −x solves?) = (False, True).

``solve`` substitutes exact derivatives; ``check`` uses central differences at several x.
"""

import math

PARAMS = {"a": 5.0}
ANSWER = (False, True)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": -3.0}]
XS = (0.3, 0.9, 1.4)


def _residual(a, y, dy, x):
    return dy ** 2 - a * x * y - a * x * x - 1


def solve(a=5.0):
    exp_ok = all(abs(_residual(a, math.exp(a * x), a * math.exp(a * x), x)) < 1e-9 for x in XS)
    line_ok = all(abs(_residual(a, -x, -1.0, x)) < 1e-9 for x in XS)
    return (exp_ok, line_ok)


def check(a=5.0):
    h = 1e-6

    def ok(f):
        return all(abs(_residual(a, f(x), (f(x + h) - f(x - h)) / (2 * h), x)) < 1e-5 * max(1.0, abs(f(x)) ** 2)
                   for x in XS)

    return (ok(lambda x: math.exp(a * x)), ok(lambda x: -x))
