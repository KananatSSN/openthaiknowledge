"""ข้อ 1.3 — f = sin(xy): f_y = x cos(xy), f_yy = −x² sin(xy), f_yyy = −x³cos(xy); at (1, π): −cos π = 1.

The answer is f_yyy at the point. ``check`` takes Taylor coefficients in y by the Cauchy integral (f_yyy = 3!·c₃).
"""

import cmath
import math

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"p": (1.0, math.pi)}
ANSWER = 1.0
VARIANTS = [{"p": (2.0, 0.5)}, {"p": (0.5, 1.0)}, {"p": (-1.0, 2.0)}]
TOL = 1e-8


def solve(p=(1.0, math.pi)):
    x, y = p
    return -x ** 3 * math.cos(x * y)


def check(p=(1.0, math.pi)):
    x, y = p
    return 6 * taylor(lambda z: cmath.sin(x * z), y, 4)[3]
