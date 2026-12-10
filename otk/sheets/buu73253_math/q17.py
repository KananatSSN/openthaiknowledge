"""ข้อ 17 — การแปลงฟูเรียร์ของ f = A บน |x| < a (A = 2, a = 1), with F(ω) = ∫ f(x)e^{−iωx} dx: F(ω) = 2A sin(aω)/ω = 4 sin ω/ω.

The answer is (2A, a) = (4, 1) in F(ω) = 2A sin(aω)/ω. ``check`` integrates f(x)cos ωx by Gauss quadrature, finds the
first zero of F by bisection (ω₀ = π/a) and reads 2A off the limit F(ω)→2Aa as ω → 0.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"A": 2.0, "a": 1.0}
ANSWER = (4.0, 1.0)
VARIANTS = [{"A": 1.0}, {"a": 2.0}, {"A": 0.5, "a": 0.5}]
TOL = 1e-7
NOTE = ("The paper prints no answer. The recorded answer uses F(ω) = ∫ f(x)e^{−iωx} dx; with the 1/√(2π) "
        "convention it is (2A/√(2π)) sin(aω)/ω = 2√(2/π) sin ω/ω.")


def solve(A=2.0, a=1.0):
    return (2 * A, a)


def check(A=2.0, a=1.0):
    def big_f(w):
        return gauss(lambda x: A * math.cos(w * x), -a, a)

    lo, hi = 1e-3, 1e-3
    while big_f(hi) > 0:
        hi *= 1.5
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if big_f(mid) > 0 else (lo, mid)
    width = math.pi / ((lo + hi) / 2)
    return (big_f(1e-6) / width, width)
