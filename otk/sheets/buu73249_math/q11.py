"""ข้อ 11 — x³y‴ − k y = 0 (k = 6), Cauchy–Euler: r(r − 1)(r − 2) = k, i.e. (r − 3)(r² + 2) = 0 for k = 6, so
y = C₁x³ + C₂cos(√2 ln x) + C₃sin(√2 ln x), x > 0.

The answer is (real root, α, β) for roots r₁ and α ± iβ: (3, 0, √2). ``solve`` deflates the cubic by its real root
(found by bisection); ``check`` measures x³(xʳ)‴/xʳ − k at four r (the third derivative by a Cauchy integral), fits a cubic with numpy and
takes its roots.
"""

import cmath
import math

import numpy as np

PARAMS = {"k": 6.0}
ANSWER = (3.0, 0.0, math.sqrt(2))
VARIANTS = [{"k": 24.0}, {"k": 60.0}, {"k": 1.0}]
TOL = 1e-6


def solve(k=6.0):
    def p(r):
        return r * (r - 1) * (r - 2) - k

    lo, hi = 2.0, 2.0 + k
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if p(mid) < 0 else (lo, mid)
    r1 = (lo + hi) / 2
    # r³ − 3r² + 2r − k = (r − r₁)(r² + br + c): b = r₁ − 3, c = 2 + r₁ b
    b = r1 - 3
    c = 2 + r1 * b
    return (r1, -b / 2, math.sqrt(c - b * b / 4))


def check(k=6.0):
    x, rho, m = 1.3, 0.4, 64

    def residual(r):
        """x³·(tʳ)‴/xʳ − k, the third derivative by the Cauchy integral on |t − x| = rho."""
        total = sum((x + rho * cmath.exp(2j * math.pi * j / m)) ** r * cmath.exp(-6j * math.pi * j / m) for j in range(m))
        d3 = (total / m / rho ** 3).real * 6
        return x ** 3 * d3 / x ** r - k

    rs = [-1.0, 0.5, 2.0, 3.5]
    roots = np.roots(np.polyfit(rs, [residual(r) for r in rs], 3))
    real = [z.real for z in roots if abs(z.imag) < 1e-6]
    pair = [z for z in roots if z.imag > 1e-6]
    return (float(real[0]), float(pair[0].real), float(pair[0].imag))
