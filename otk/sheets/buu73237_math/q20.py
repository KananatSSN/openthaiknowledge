"""ข้อ 16 (digest 20) — lim_{x→0⁺} x^p ln x (p = 1/2) = 0 (ln x/x^{−p} by L'Hôpital: −x^p/p → 0).

The answer is 0. ``check`` evaluates at x = e^{−400} through logarithms.
"""

import math

PARAMS = {"p": 0.5}
ANSWER = 0.0
VARIANTS = [{"p": 1.0}, {"p": 0.25}, {"p": 2.0}]
TOL = 1e-9


def solve(p=0.5):
    return 0.0


def check(p=0.5):
    L = -400.0
    return math.exp(p * L) * L
