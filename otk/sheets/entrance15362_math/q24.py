"""ข้อ 24 — z̄₁z₂ − z₁z̄₂ = 2i·ab·sin θ, so c = 1 and d = −1.

``check`` solves the real and imaginary parts for sample numbers."""
from cmath import exp

PARAMS = {'m': 5, 'n': 2}
ANSWER = 3
VARIANTS = [{'m': 7}, {'n': 4}]


def solve(m=5, n=2):
    return m - n


def check(m=5, n=2):
    a, b, t = 2.5, 1.7, 0.6
    z1, z2 = complex(a), b * exp(1j * t)
    u, v = z1.conjugate() * z2, z1 * z2.conjugate()
    w = 2j * abs(z1 * z2) * exp(1j * t).imag
    det = u.real * v.imag - v.real * u.imag
    c = (w.real * v.imag - v.real * w.imag) / det
    d = (u.real * w.imag - w.real * u.imag) / det
    return m * c + n * d
