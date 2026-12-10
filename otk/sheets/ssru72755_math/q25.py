"""ข้อ 8 — in R[x]/⟨x² + x + 1⟩ (x² = −x − 1), (2x − 3)⁻¹ = (−2x − 5)/19.

The answer is (a, b) for a + bx. ``solve`` solves (u₀ + u₁x)(a + bx) = 1 by Cramer's rule; ``check`` inverts u₀ + u₁ω at a root ω of
x² + x + 1 in C and reads off a, b.
"""

import cmath

PARAMS = {"u": (-3.0, 2.0)}
ANSWER = (-5 / 19, -2 / 19)
VARIANTS = [{"u": (1.0, 1.0)}, {"u": (0.0, 1.0)}, {"u": (2.0, -5.0)}]
TOL = 1e-12


def solve(u=(-3.0, 2.0)):
    u0, u1 = u
    # (u0 + u1x)(a + bx) = (u0a − u1b) + (u1a + u0b − u1b)x
    m = ((u0, -u1), (u1, u0 - u1))
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return ((1 * m[1][1]) / det, (-m[1][0]) / det)


def check(u=(-3.0, 2.0)):
    w = (-1 + cmath.sqrt(-3)) / 2
    z = 1 / (u[0] + u[1] * w)
    b = z.imag / w.imag
    return (z.real - b * w.real, b)
