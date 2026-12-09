"""ข้อ 1 — ∫ cos(k√x)/√x dx (k = 1): u = k√x, du = k/(2√x)dx, so (2/k) sin(k√x) + C = 2 sin √x + C.

The answer is 2/k. ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = 2.0
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-8


def solve(k=1.0):
    return 2 / k


def check(k=1.0):
    return fit(lambda x: math.cos(k * math.sqrt(x)) / math.sqrt(x), [lambda x: math.sin(k * math.sqrt(x))], 0.5,
               sample(0.6, 2.0, 10))[0]
