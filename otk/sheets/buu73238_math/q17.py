"""ข้อ 17 — R inside r = 6 sin θ and outside r = 2 + 2 sin θ: they meet at sin θ = 1/2, θ = π/6 and 5π/6;
∬_R x dA = ∫_{π/6}^{5π/6}∫_{2+2sin θ}^{6 sin θ} r cos θ · r dr dθ = 0 (R is symmetric about the y-axis).

The paper asks for the bounds only; the answer records (θ-limits, ∬x dA, area) = ((π/6, 5π/6), 0, 4π). ``solve`` uses the
closed forms; ``check`` finds the crossing by bisection and integrates by Gauss quadrature in θ.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 6.0}
VARIANTS = [{"a": 4.5}, {"a": 10.0}, {"a": 5.0}]
TOL = 1e-9
NOTE = "The paper asks for the bounds only; recorded as the θ-limits, the value of the integral and the area."


def solve(a=6.0):
    """Circle r = a sin θ against the cardioid r = 2 + 2 sin θ (a > 2): sin θ₀ = 2/(a − 2)."""
    t0 = math.asin(2 / (a - 2))
    t1 = math.pi - t0
    # ½∫(a² sin² − 4 − 8 sin − 4 sin²)
    s2 = (t1 - t0) / 2 - (math.sin(2 * t1) - math.sin(2 * t0)) / 4
    s1 = math.cos(t0) - math.cos(t1)
    area = ((a * a - 4) * s2 - 8 * s1 - 4 * (t1 - t0)) / 2
    return ((t0, t1), 0.0, area)


def check(a=6.0):
    lo, hi = 0.0, math.pi / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if a * math.sin(mid) < 2 + 2 * math.sin(mid) else (lo, mid)
    t0 = (lo + hi) / 2
    t1 = math.pi - t0

    def inner(th, power):
        r1, r2 = 2 + 2 * math.sin(th), a * math.sin(th)
        return (r2 ** (power + 2) - r1 ** (power + 2)) / (power + 2)

    moment = gauss(lambda th: math.cos(th) * inner(th, 1), t0, t1, 64)
    area = gauss(lambda th: inner(th, 0), t0, t1, 64)
    return ((t0, t1), moment, area)


ANSWER = solve()
