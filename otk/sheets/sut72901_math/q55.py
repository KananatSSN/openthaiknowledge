"""ข้อ 55–56 — ∇f ของ f = eᶻ cos y − z sin x ที่ p = (0, 0, 0): ⟨−z cos x, −eᶻ sin y, eᶻ cos y − sin x⟩ = ⟨0, 0, 1⟩.

``check``: central differences.
"""

import math

PARAMS = {"p": (0.0, 0.0, 0.0)}
ANSWER = (0.0, 0.0, 1.0)
VARIANTS = [{"p": (1.0, 0.5, 0.2)}, {"p": (0.3, -1.0, 1.0)}, {"p": (2.0, 2.0, -1.0)}]
TOL = 1e-7


def _f(x, y, z):
    return math.exp(z) * math.cos(y) - z * math.sin(x)


def solve(p=(0.0, 0.0, 0.0)):
    x, y, z = p
    return (-z * math.cos(x), -math.exp(z) * math.sin(y), math.exp(z) * math.cos(y) - math.sin(x))


def check(p=(0.0, 0.0, 0.0)):
    h = 1e-5
    out = []
    for i in range(3):
        up, dn = list(p), list(p)
        up[i] += h
        dn[i] -= h
        out.append(round((_f(*up) - _f(*dn)) / (2 * h), 10))
    return tuple(out)
