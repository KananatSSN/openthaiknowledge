"""ข้อ 20 — M₁₁ = a² − 6 gives a = ±2√6 and M₂₂ keeps a = −2√6; C₃₁ = 3 − a(2a + √6).

``check`` finds the common root by halving M₂₂ on each side."""
from math import sqrt

PARAMS = {'k': 6, 'm11': 18, 'm22': -12}
ANSWER = -33
VARIANTS = [{'k': 1, 'm11': -2, 'm22': -2}, {'k': 4, 'm11': 10, 'm22': -8}]


def solve(k=6, m11=18, m22=-12):
    # −a² − √k·a = M₂₂ and a² = M₁₁ + 6, so √k·a = −(M₂₂ + a²)
    a2 = m11 + 6
    return 3 - 2 * a2 + (m22 + a2)


def check(k=6, m11=18, m22=-12):
    s = sqrt(k)
    found = []
    for far in (-60.0, 60.0):
        lo, hi = -s / 2, far            # M₂₂ falls away on both sides of −√k/2
        for _ in range(200):
            a = (lo + hi) / 2
            lo, hi = (a, hi) if a * a - a * (2 * a + s) > m22 else (lo, a)
        if abs(a * a - 3 * 2 - m11) < 1e-9:
            found.append(a)
    a, = found
    return 1 * 3 - (2 * a + s) * a
