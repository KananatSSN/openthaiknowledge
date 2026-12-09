"""ข้อ 25 — วงกลมฉายรังสี dA/dt = q (q = 0.5 cm²/min), เส้นผ่านศูนย์กลาง D = 4: A = πr², dA/dt = 2πr dr/dt, so
dr/dt = q/(2π(D/2)) = 1/(8π) cm/min.

The answer is 1/(8π). ``check`` differences A(r) numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"q": 0.5, "D": 4.0}
ANSWER = 1 / (8 * math.pi)
VARIANTS = [{"q": 2.0}, {"D": 10.0}, {"q": 1.0, "D": 1.0}]
TOL = 1e-9


def solve(q=0.5, D=4.0):
    return q / (2 * math.pi * D / 2)


def check(q=0.5, D=4.0):
    return q / deriv(lambda r: math.pi * r * r, D / 2)
