"""ข้อ 26 — lim Sₙ = r₁/(1 − ρ) = 111000/0.9 = 123,333.33… (|ρ| < 1). ``check`` sums 400 terms."""

from ._seq import geometric

PARAMS = {"P": 111.0, "Q": 0.111}
ANSWER = 111000 / 0.9
VARIANTS = [{"Q": 0.888}, {"P": 8.0, "Q": 1.0}, {"P": 1.0, "Q": 0.008}]


def solve(P=111.0, Q=0.111):
    rho = (Q / P) ** (1 / 3)
    return P / rho ** 3 / (1 - rho)


def check(P=111.0, Q=0.111):
    return sum(geometric(4, P, 7, Q))
