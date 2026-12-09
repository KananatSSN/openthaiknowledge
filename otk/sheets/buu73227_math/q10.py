"""ข้อ 10 — lim_{x→2} f = F = −3, lim_{x→2} 3g = 15 so lim g = G = 5: lim (f² − 6g) = F² − 6G = 9 − 30 = −21.

The answer is -21.0. ``check`` builds concrete f, g with those limits (f = F + (x − 2), g = G + sin(x − 2), each undefined at
x = 2 itself) and evaluates around 2 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"F": -3.0, "G3": 15.0}
ANSWER = -21.0
VARIANTS = [{"F": 1.0}, {"G3": -6.0}, {"F": 4.0, "G3": 3.0}]
TOL = 1e-8


def solve(F=-3.0, G3=15.0):
    G = G3 / 3
    return F * F - 6 * G


def check(F=-3.0, G3=15.0):
    G = G3 / 3

    def f(x):
        return F + (x - 2) + 0 / (x - 2)

    def g(x):
        return G + math.sin(x - 2)

    return near(lambda x: f(x) ** 2 - 6 * g(x), 2.0)
