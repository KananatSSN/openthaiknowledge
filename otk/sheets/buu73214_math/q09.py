"""ข้อ 9 — ∫ e^{a − cot x} csc²x dx (a = 5): d(a − cot x) = csc²x dx, so e^{a − cot x} + C. The answer is the coefficient 1 on
e^{a − cot x}; with the integrand scaled by k it is k.

``check`` fits quadrature values on e^{a − cot x} (``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"a": 5.0, "k": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 0.0}, {"k": 3.0}, {"a": -2.0, "k": -0.5}]
TOL = 1e-8


def solve(a=5.0, k=1.0):
    return k


def check(a=5.0, k=1.0):
    def g(x):
        return math.exp(a - 1 / math.tan(x))

    return fit(lambda x: k * g(x) / math.sin(x) ** 2, [g], 0.8, sample(0.9, 1.5, 10))[0]
