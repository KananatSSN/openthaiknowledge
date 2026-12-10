"""ข้อ 3 — ฟังก์ชัน f(ρ, φ, θ) เมื่อแปลง (x² + y² + z²)^{m/2} dz dy dx เป็นพิกัดทรงกลม (m = −1).

dV = ρ² sin φ dρ dφ dθ, so f = ρ^{m+2} sin φ: for m = −1, f = ρ sin φ. The answer is the
exponents of (ρ, sin φ) in f: (1, 1).

``check`` computes the Jacobian of (ρ, φ, θ) ↦ (x, y, z) by finite differences at sample
points and reads the exponents off ratios.
"""

import math

import numpy as np

PARAMS = {"m": -1}
ANSWER = (1, 1)
VARIANTS = [{"m": 0}, {"m": 1}, {"m": -2}]
TOL = 1e-6


def solve(m=-1):
    return (m + 2, 1)


def _f(m, rho, phi, theta, h=1e-5):
    def point(r, p, t):
        return np.array([r * math.sin(p) * math.cos(t), r * math.sin(p) * math.sin(t), r * math.cos(p)])

    base = (rho, phi, theta)
    cols = []
    for i in range(3):
        up, dn = list(base), list(base)
        up[i] += h
        dn[i] -= h
        cols.append((point(*up) - point(*dn)) / (2 * h))
    return abs(np.linalg.det(np.column_stack(cols))) * rho ** m


def check(m=-1):
    rho_power = math.log(_f(m, 2.0, 0.7, 0.3) / _f(m, 1.0, 0.7, 0.3)) / math.log(2.0)
    sin_power = math.log(_f(m, 1.0, 1.2, 0.3) / _f(m, 1.0, 0.5, 0.3)) / math.log(math.sin(1.2) / math.sin(0.5))
    return (rho_power, sin_power)
