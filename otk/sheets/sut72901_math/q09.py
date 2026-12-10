"""ข้อ 9 — d/dx (x sech x) = sech x − x sech x tanh x: option 5. The answer is the tuple of matching options.

``solve`` compares with the product-rule formula; ``check`` with a central difference.
"""

import math

PARAMS = {"xs": (0.3, 1.1, -0.8)}
ANSWER = (5,)
VARIANTS = [{"xs": (2.0, -1.5)}, {"xs": (0.05,)}, {"xs": (3.0, 0.7, -2.2)}]


def _sech(x):
    return 1 / math.cosh(x)


OPTIONS = {1: lambda x: _sech(x) * math.tanh(x), 2: lambda x: _sech(x) ** 2, 3: lambda x: -_sech(x) * math.tanh(x),
           4: lambda x: -_sech(x) ** 2, 5: lambda x: _sech(x) - x * _sech(x) * math.tanh(x)}


def solve(xs=(0.3, 1.1, -0.8)):
    def d(x):
        return 1 * _sech(x) + x * (-_sech(x) * math.tanh(x))

    return tuple(k for k, f in OPTIONS.items() if all(abs(f(x) - d(x)) < 1e-12 for x in xs))


def check(xs=(0.3, 1.1, -0.8)):
    h = 1e-6

    def d(x):
        return ((x + h) * _sech(x + h) - (x - h) * _sech(x - h)) / (2 * h)

    return tuple(k for k, f in OPTIONS.items() if all(abs(f(x) - d(x)) < 1e-8 for x in xs))
