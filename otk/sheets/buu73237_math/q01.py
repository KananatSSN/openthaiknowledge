"""ข้อ 1 — หมุนพื้นที่ระหว่าง x = y², y = b (b = 4) และแกน y รอบแกน y: discs π∫₀ᵇ y⁴ dy = πb⁵/5 = 1024π/5.

The answer is 1024π/5. ``check`` uses shells in x (x from 0 to b², height b − √x) with Gauss quadrature after x = s².
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0}
ANSWER = 1024 * math.pi / 5
VARIANTS = [{"b": 1.0}, {"b": 2.0}, {"b": 3.0}]
TOL = 1e-9


def solve(b=4.0):
    return math.pi * b ** 5 / 5


def check(b=4.0):
    # shells: 2π x (b − √x) dx with x = s², dx = 2s ds
    return gauss(lambda s: 2 * math.pi * s * s * (b - s) * 2 * s, 0.0, b)
