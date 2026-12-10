"""ข้อ 9 — L{f}, f = a on (0, c₁), k t² on [c₁, c₂), b for t ≥ c₂ (a = 2, k = 1/2, b = −1, c₁ = 1, c₂ = π):
f = a + (kt² − a)u_{c₁} + (b − kt²)u_{c₂}, and L{g(t)u_c} = e^{−cs}L{g(t + c)} with L{k(t + c)²} = k(2/s³ + 2c/s² + c²/s):
2/s − 3e^{−s}/(2s) + e^{−s}/s² + e^{−s}/s³ − e^{−πs}(π²/(2s) + 1/s + π/s² + 1/s³).

The answer is F at s = 1, 2, 3. ``check`` integrates numerically, cut at c₁ and c₂ (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 2.0, "k": 0.5, "b": -1.0, "c1": 1.0, "c2": math.pi}
S = (1.0, 2.0, 3.0)
ANSWER = tuple(2 / s - 1.5 * math.exp(-s) / s + math.exp(-s) / s ** 2 + math.exp(-s) / s ** 3
               - math.exp(-math.pi * s) * (math.pi ** 2 / (2 * s) + 1 / s + math.pi / s ** 2 + 1 / s ** 3) for s in S)
VARIANTS = [{"a": 0.0}, {"c2": 2.0}, {"k": 1.0, "b": 3.0, "c1": 0.5}]
TOL = 1e-8


def _shifted(k, c, s):
    return k * (2 / s ** 3 + 2 * c / s ** 2 + c * c / s)


def solve(a=2.0, k=0.5, b=-1.0, c1=1.0, c2=math.pi):
    return tuple(a / s + math.exp(-c1 * s) * (_shifted(k, c1, s) - a / s) + math.exp(-c2 * s) * (b / s - _shifted(k, c2, s))
                 for s in S)


def check(a=2.0, k=0.5, b=-1.0, c1=1.0, c2=math.pi):
    def f(t):
        return a if t < c1 else (k * t * t if t < c2 else b)

    return tuple(transform(f, s, (c1, c2)) for s in S)
