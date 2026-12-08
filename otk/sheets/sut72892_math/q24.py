"""ข้อ 24–26 — ลำดับเรขาคณิต r₄ = P, r₇ = Q (P = 111, Q = 0.111): ratio (Q/P)^{1/3} = 0.1. ข้อ 24: r₁₀ = Q·ratio³ = 0.000111.

``check`` lists the terms.
"""

from ._seq import geometric

PARAMS = {"P": 111.0, "Q": 0.111}
ANSWER = 0.000111
VARIANTS = [{"Q": 0.888}, {"P": 8.0, "Q": 1.0}, {"P": 1.0, "Q": 0.008}]


def solve(P=111.0, Q=0.111):
    return Q * Q / P


def check(P=111.0, Q=0.111):
    return geometric(4, P, 7, Q)[9]
