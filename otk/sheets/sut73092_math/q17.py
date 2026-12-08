"""ข้อ 17 — ปริมาตร = a∫₀^{√c}(c − y²) dy = a(2/3)c^{3/2} = 72 (a = 4, c = 9). ``check``: Gauss–Legendre."""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"a": 4.0, "c": 9.0}
ANSWER = 72.0
VARIANTS = [{"a": 2.0}, {"c": 4.0}, {"a": 1.0, "c": 16.0}]


def solve(a=4.0, c=9.0):
    return a * 2 / 3 * c ** 1.5


def check(a=4.0, c=9.0):
    return gauss2(lambda x, y: c - y * y, 0.0, a, lambda x: 0.0, lambda x: math.sqrt(c), n=8)
