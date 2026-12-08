"""ข้อ 25 — S₅ = r₁(1 − ρ⁵)/(1 − ρ), r₁ = P/ρ³ = 111000, ρ = 0.1: 123,332.1. ``check`` sums the listed terms."""

from ._seq import geometric

PARAMS = {"P": 111.0, "Q": 0.111}
ANSWER = 123332.1
VARIANTS = [{"Q": 0.888}, {"P": 8.0, "Q": 1.0}, {"P": 1.0, "Q": 0.008}]


def solve(P=111.0, Q=0.111):
    rho = (Q / P) ** (1 / 3)
    first = P / rho ** 3
    return first * (1 - rho ** 5) / (1 - rho)


def check(P=111.0, Q=0.111):
    return sum(geometric(4, P, 7, Q)[:5])
