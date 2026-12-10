"""ข้อ 25 — S₅ = r₁(1 − ρ⁵)/(1 − ρ) with r₁ = −1024: −820. ``check`` lists the terms."""

from ._geo import ratio, terms

PARAMS = {"P": -64.0, "Q": 1.0}
ANSWER = -820.0
VARIANTS = [{"Q": -1.0}, {"P": 8.0, "Q": 1.0}, {"P": 27.0, "Q": -1.0}]


def _s5(P, Q):
    rho = ratio(3, P, 6, Q)
    first = P / rho ** 2
    return first * (1 - rho ** 5) / (1 - rho)


def solve(P=-64.0, Q=1.0):
    return _s5(P, Q)


def check(P=-64.0, Q=1.0):
    return sum(terms(3, P, 6, Q)[:5])
