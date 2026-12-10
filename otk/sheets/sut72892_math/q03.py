"""ข้อ 3 — ∫_a^{π/2} cot x dx (a = π/6) = −ln sin a = ln 2.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": math.pi / 6}
ANSWER = math.log(2)
VARIANTS = [{"a": math.pi / 4}, {"a": math.pi / 3}, {"a": 0.3}]


def solve(a=math.pi / 6):
    return -math.log(math.sin(a))


def check(a=math.pi / 6):
    return gauss(lambda x: 1 / math.tan(x), a, math.pi / 2)
