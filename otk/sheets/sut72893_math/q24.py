"""ข้อ 24–26 — ลำดับเรขาคณิต r₃ = P, r₆ = Q (P = −64, Q = 1): ratio ρ = −1/4. ข้อ 24: r₂ = P/ρ = 256. ``check`` lists the terms."""

from ._geo import ratio, terms

PARAMS = {"P": -64.0, "Q": 1.0}
ANSWER = 256.0
VARIANTS = [{"Q": -1.0}, {"P": 8.0, "Q": 1.0}, {"P": 27.0, "Q": -1.0}]


def solve(P=-64.0, Q=1.0):
    return P / ratio(3, P, 6, Q)


def check(P=-64.0, Q=1.0):
    return terms(3, P, 6, Q)[1]
