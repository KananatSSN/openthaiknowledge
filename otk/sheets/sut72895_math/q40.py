"""ข้อ 40 — อนุพันธ์ของ x²y − yz³ + z ในทิศ ⟨2, 1, −2⟩ ที่ (1, −2, 0): ∇f • u/|u| = (−8 + 1 − 2)/3 = −3.

``check`` differentiates f along the unit direction numerically.
"""

import math

from . import q39

PARAMS = {"p": (1.0, -2.0, 0.0), "u": (2.0, 1.0, -2.0)}
ANSWER = -3.0
VARIANTS = [{"u": (1.0, 0.0, 0.0)}, {"p": (1.0, 1.0, 1.0)}, {"p": (2.0, 0.0, -1.0), "u": (0.0, 3.0, 4.0)}]
TOL = 1e-6


def solve(p=(1.0, -2.0, 0.0), u=(2.0, 1.0, -2.0)):
    g = q39.solve(p)
    n = math.sqrt(sum(c * c for c in u))
    return sum(a * b for a, b in zip(g, u)) / n


def check(p=(1.0, -2.0, 0.0), u=(2.0, 1.0, -2.0)):
    n = math.sqrt(sum(c * c for c in u))
    h = 1e-5
    up = [a + h * b / n for a, b in zip(p, u)]
    dn = [a - h * b / n for a, b in zip(p, u)]
    return (q39._f(*up) - q39._f(*dn)) / (2 * h)
