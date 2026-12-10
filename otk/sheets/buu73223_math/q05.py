"""ข้อ 5 — ∫ k sec²x/√(1 + tan x) dx (k = 5): with u = 1 + tan x, ∫ k u^{−1/2} du = 2k√(1 + tan x) + C = 10√(1 + tan x) + C.

The answer is 2k = 10. ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 5.0}
ANSWER = 10.0
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=5.0):
    return 2 * k


def check(k=5.0):
    return fit(lambda x: k / math.cos(x) ** 2 / math.sqrt(1 + math.tan(x)), [lambda x: math.sqrt(1 + math.tan(x))], 0.0,
               sample(0.1, 1.0, 10))[0]
