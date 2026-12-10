"""ข้อ 6 — ∫(x² + 1)e^{kx}dx (k = 3) = e^{kx}(x²/k − 2x/k² + 2/k³ + 1/k) + C = e^{3x}(x²/3 − 2x/9 + 11/27) + C;
basis (x²e^{kx}, x e^{kx}, e^{kx}).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [-1.0, 1.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 3.0}
ANSWER = (1 / 3, -2 / 9, 11 / 27)
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=3.0):
    return (1 / k, -2 / k ** 2, 2 / k ** 3 + 1 / k)


def check(k=3.0):
    basis = [lambda x: x * x * math.exp(k * x), lambda x: x * math.exp(k * x), lambda x: math.exp(k * x)]
    return fit(lambda x: (x * x + 1) * math.exp(k * x), basis, 0.0, sample(-1.0, 1.0, 16))
