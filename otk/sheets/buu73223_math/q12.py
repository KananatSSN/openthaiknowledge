"""ข้อ 12 — ปริมาตรเมื่อหมุนบริเวณระหว่าง y = x² กับ y = c (c = 4) รอบแกน x: washers π∫(c² − x⁴)dx over |x| ≤ √c
= π(2c²√c − 2c^{5/2}/5) = (8/5)πc^{5/2} = 256π/5.

The answer is 256π/5. ``check`` integrates the washer area by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 4.0}
ANSWER = 256 * math.pi / 5
VARIANTS = [{"c": 1.0}, {"c": 9.0}, {"c": 2.0}]
TOL = 1e-10


def solve(c=4.0):
    return 8 / 5 * math.pi * c ** 2.5


def check(c=4.0):
    r = math.sqrt(c)
    return gauss(lambda x: math.pi * (c * c - x ** 4), -r, r)
