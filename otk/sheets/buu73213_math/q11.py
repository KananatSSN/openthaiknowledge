"""ข้อ 11 — ∫e^{k tan x} sec²x dx (k = 1): u = tan x, so e^{k tan x}/k + C.

The answer is the coefficient 1/k on e^{k tan x}. ``check`` fits quadrature values on x ∈ [0, 1.2] (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return 1 / k


def check(k=1.0):
    return fit(lambda x: math.exp(k * math.tan(x)) / math.cos(x) ** 2, [lambda x: math.exp(k * math.tan(x))], 0.0,
               sample(0.1, 1.2, 10))[0]
