"""ข้อ 2 — tan is uniformly continuous on (0, b) (b = π/4): |tan x − tan y| ≤ sec²(b)|x − y| = 2|x − y| (MVT), so δ = ε/2.

A "show that" item; the answer records the Lipschitz constant sec² b = 1/cos² b. ``check`` takes the largest difference quotient over a
fine grid of (0, b).
"""

import math

PARAMS = {"b": math.pi / 4}
ANSWER = 2.0
VARIANTS = [{"b": math.pi / 6}, {"b": math.pi / 3}, {"b": 1.0}]
TOL = 1e-3
NOTE = "A 'show that' item; recorded as the Lipschitz constant that gives the δ."


def solve(b=math.pi / 4):
    return 1 / math.cos(b) ** 2


def check(b=math.pi / 4):
    h = 1e-7
    return max((math.tan(x + h) - math.tan(x)) / h for x in (b * i / 20000 for i in range(1, 20000)))
