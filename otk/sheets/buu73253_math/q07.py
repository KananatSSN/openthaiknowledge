"""ข้อ 7 — L{f}, f = a on (0, c₁), k t³ on [c₁, c₂), b for t ≥ c₂ (a = −1, k = 1/2, b = 2, c₁ = 1, c₂ = π):
f = a + (kt³ − a)u_{c₁} + (b − kt³)u_{c₂}, with L{k(t + c)³} = k(6/s⁴ + 6c/s³ + 3c²/s² + c³/s):
−1/s + e^{−s}(3/(2s) + 3/(2s²) + 3/s³ + 3/s⁴) + e^{−πs}(2/s − π³/(2s) − 3π²/(2s²) − 3π/s³ − 3/s⁴).

The answer is F at s = 1, 2, 3. ``check`` integrates numerically, cut at c₁ and c₂ (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": -1.0, "k": 0.5, "b": 2.0, "c1": 1.0, "c2": math.pi}
S = (1.0, 2.0, 3.0)
P = math.pi
ANSWER = tuple(-1 / s + math.exp(-s) * (1.5 / s + 1.5 / s ** 2 + 3 / s ** 3 + 3 / s ** 4)
               + math.exp(-P * s) * (2 / s - P ** 3 / (2 * s) - 1.5 * P ** 2 / s ** 2 - 3 * P / s ** 3 - 3 / s ** 4) for s in S)
VARIANTS = [{"a": 0.0}, {"c2": 2.0}, {"k": 1.0, "b": -3.0, "c1": 0.5}]
TOL = 1e-8


def _shifted(k, c, s):
    return k * (6 / s ** 4 + 6 * c / s ** 3 + 3 * c * c / s ** 2 + c ** 3 / s)


def solve(a=-1.0, k=0.5, b=2.0, c1=1.0, c2=math.pi):
    return tuple(a / s + math.exp(-c1 * s) * (_shifted(k, c1, s) - a / s) + math.exp(-c2 * s) * (b / s - _shifted(k, c2, s))
                 for s in S)


def check(a=-1.0, k=0.5, b=2.0, c1=1.0, c2=math.pi):
    def f(t):
        return a if t < c1 else (k * t ** 3 if t < c2 else b)

    return tuple(transform(f, s, (c1, c2)) for s in S)
