"""ข้อ 14 — 57.5 = μ − 0.75σ and 80 = μ + 1.5σ give σ = 10, μ = 65: 10/65 = 0.15.

``check`` searches σ and tests the two shares with the normal distribution."""
from math import erf, sqrt

PARAMS = {'high': 80}
ANSWER = 0.15
VARIANTS = [{'high': 90}]


def solve(high=80):
    s = (high - 57.5) / 2.25
    return round(s / (57.5 + 0.75 * s), 2)


def check(high=80):
    def below(x, m, s):
        return (1 + erf((x - m) / s / sqrt(2))) / 2
    lo, hi = 1.0, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        m = 57.5 + 0.75 * s
        lo, hi = (lo, s) if below(high, m, s) < 0.9331928 else (s, hi)
    assert abs(below(57.5, m, s) - 0.2266) < 1e-4
    return round(s / m, 2)
