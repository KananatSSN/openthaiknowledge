"""ข้อ 26 — lim Sₙ = r₁/(1 − ρ) = −1024/1.25 = −819.2. ``check`` lists the terms."""

from ._geo import ratio, terms

PARAMS = {"P": -64.0, "Q": 1.0}
ANSWER = -819.2
VARIANTS = [{"Q": -1.0}, {"P": 8.0, "Q": 1.0}, {"P": 27.0, "Q": -1.0}]


def solve(P=-64.0, Q=1.0):
    return P / ratio(3, P, 6, Q) ** 2 / (1 - ratio(3, P, 6, Q))


def check(P=-64.0, Q=1.0):
    return sum(terms(3, P, 6, Q))
