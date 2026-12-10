"""ข้อ 39 — รูปทรงกลมของ Ω: (z/ρ)·ρ² sin φ = ρ² sin φ cos φ, θ from π/2 to π (integrand z·ρ^m, m = −1).

The answer is the exponents of (ρ, sin φ, cos φ): (2, 1, 1). ``check`` builds the Jacobian by finite
differences and solves for the exponents from ratios.
"""

import math

import numpy as np

PARAMS = {"m": -1}
ANSWER = (2, 1, 1)
VARIANTS = [{"m": 0}, {"m": -2}, {"m": 1}]
TOL = 1e-6


def solve(m=-1):
    """Integrand z·ρ^m: z = ρ cos φ, so z ρ^m ρ² sin φ = ρ^{m+3} sin φ cos φ."""
    return (m + 3, 1, 1)


def _value(m, rho, phi, theta=2.0, h=1e-5):
    def point(r, p, t):
        return np.array([r * math.sin(p) * math.cos(t), r * math.sin(p) * math.sin(t), r * math.cos(p)])

    base = [rho, phi, theta]
    cols = []
    for i in range(3):
        up, dn = list(base), list(base)
        up[i] += h
        dn[i] -= h
        cols.append((point(*up) - point(*dn)) / (2 * h))
    z = point(rho, phi, theta)[2]
    return z * rho ** m * abs(np.linalg.det(np.column_stack(cols)))


def check(m=-1):
    e_rho = math.log(_value(m, 2.0, 0.6) / _value(m, 1.0, 0.6)) / math.log(2)
    a1, a2, a3 = 0.3, 0.7, 1.1
    mat = np.array([[math.log(math.sin(a1) / math.sin(a2)), math.log(math.cos(a1) / math.cos(a2))],
                    [math.log(math.sin(a1) / math.sin(a3)), math.log(math.cos(a1) / math.cos(a3))]])
    rhs = np.array([math.log(_value(m, 1.0, a1) / _value(m, 1.0, a2)), math.log(_value(m, 1.0, a1) / _value(m, 1.0, a3))])
    p, q = np.linalg.solve(mat, rhs)
    return (round(e_rho, 6), round(p, 6), round(q, 6))
