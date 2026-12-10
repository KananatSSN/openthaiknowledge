"""ข้อ 1 — ∫_{−1}^{1} 1/(px + q) dx (p = 2, q = 3) = ln((q + p)/(q − p))/p = ln √5.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"p": 2.0, "q": 3.0}
ANSWER = math.log(math.sqrt(5))
VARIANTS = [{"q": 5.0}, {"p": 1.0}, {"p": -2.0, "q": 4.0}]


def solve(p=2.0, q=3.0):
    return math.log((q + p) / (q - p)) / p


def check(p=2.0, q=3.0):
    return gauss(lambda x: 1 / (p * x + q), -1.0, 1.0)
