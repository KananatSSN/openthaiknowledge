"""ข้อ 11 — cube roots are 120° apart; z₃ = z̄₁ puts z₁ at 60°, so z₁ = 1 + √3i, z₂ = −2, z₃ = 1 − √3i and z₂ + z₃ = −1 − √3i.

The answer is (re, im) of z₂ + z₃ for modulus R and n-th roots, z₃ the conjugate of z₁. ``solve`` takes the
angle θ = 180°/n from θ ≡ −θ (mod 360°/n); ``check`` raises candidate z₁ to the n-th power and finds the
roots numerically."""

import cmath
import math

PARAMS = {'R': 2, 'n': 3}
ANSWER = (-1, -math.sqrt(3))
VARIANTS = [{'R': 3}, {'R': 1, 'n': 3}, {'R': 0.5}]


def solve(R=2, n=3):
    th = 180 / n
    z = [cmath.rect(R, math.radians(th + 360 * k / n)) for k in range(n)]
    s = z[1] + z[2]
    return (s.real, s.imag)


def check(R=2, n=3):
    for deg in range(1, 90):
        z1 = cmath.rect(R, math.radians(deg))
        w = z1 ** n
        roots = [cmath.rect(abs(w) ** (1 / n), (cmath.phase(w) + 2 * math.pi * k) / n) for k in range(n)]
        conj = [r for r in roots if abs(r - z1.conjugate()) < 1e-9]
        if conj:
            z3 = conj[0]
            z2 = next(r for r in roots if abs(r - z1) > 1e-9 and abs(r - z3) > 1e-9)
            s = z2 + z3
            return (s.real, s.imag)
    return None
