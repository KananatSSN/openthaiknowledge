"""ข้อ 15 — lim_{x→∞} ln x/x^p (p = 1/2) = 0 (any positive power beats the logarithm; by L'Hôpital, (1/x)/(p x^{p−1}) = 1/(p x^p) → 0).

The answer is 0. ``check`` evaluates at x = e^{400} through logarithms (ln x = 400).
"""

import math

PARAMS = {"p": 0.5}
ANSWER = 0.0
VARIANTS = [{"p": 1.0}, {"p": 0.25}, {"p": 2.0}]
TOL = 1e-9


def solve(p=0.5):
    return 0.0


def check(p=0.5):
    L = 400.0                                       # ln x
    return L * math.exp(-p * L)
