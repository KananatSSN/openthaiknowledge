"""ข้อ 8 — f = (x − 1)h(x), g = (x − 1)r(x) with h(1) = 2, r(1) = 3: lim_{x→1} f/g = lim h/r = h(1)/r(1) = 2/3 (h, r continuous).

The answer is h(1)/r(1). ``check`` builds concrete continuous h, r with those values (h = h₁ + (x − 1)sin x,
r = r₁ + (x − 1)²) and evaluates f/g around 1 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"h1": 2.0, "r1": 3.0}
ANSWER = 2 / 3
VARIANTS = [{"h1": -1.0}, {"r1": 0.5}, {"h1": 5.0, "r1": -2.0}]
TOL = 1e-8


def solve(h1=2.0, r1=3.0):
    return h1 / r1


def check(h1=2.0, r1=3.0):
    def ratio(x):
        return (x - 1) * (h1 + (x - 1) * math.sin(x)) / ((x - 1) * (r1 + (x - 1) ** 2))

    return near(ratio, 1.0)
