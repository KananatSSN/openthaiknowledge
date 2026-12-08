"""ข้อ 10 — รูปทรงกลมของปริพันธ์ข้อ 9 ที่มีกรวย z = k r (k = 1) และทรงกลม ρ = a√2 (a = 3).

The cone z = k r is φ = arctan(1/k) = π/4; the sphere is ρ = a√2 = 3√2; the integrand
z/(x² + y² + z²)·ρ² sin φ = ρ sin φ cos φ. The answer is (φ_max, ρ_max, exponents of
(ρ, sin φ, cos φ)) = (π/4, 3√2, (1, 1, 1)).

``check`` reads φ at a point of the cone, ρ at a point of the sphere, and the exponents
from ratios of z/ρ²·(Jacobian), the Jacobian found by finite differences.
"""

import math

import numpy as np

PARAMS = {"a": 3.0, "k": 1.0}
ANSWER = (math.pi / 4, 3 * math.sqrt(2), (1, 1, 1))
VARIANTS = [{"a": 1.0}, {"k": math.sqrt(3)}, {"a": 2.0, "k": 1 / math.sqrt(3)}]
TOL = 1e-6


def solve(a=3.0, k=1.0):
    return (math.atan(1 / k), a * math.sqrt(2), (1, 1, 1))


def _integrand(rho, phi, theta=2.0, h=1e-5):
    def point(r, p, t):
        return np.array([r * math.sin(p) * math.cos(t), r * math.sin(p) * math.sin(t), r * math.cos(p)])

    base = [rho, phi, theta]
    cols = []
    for i in range(3):
        up, dn = list(base), list(base)
        up[i] += h
        dn[i] -= h
        cols.append((point(*up) - point(*dn)) / (2 * h))
    x, y, z = point(rho, phi, theta)
    return z / (x * x + y * y + z * z) * abs(np.linalg.det(np.column_stack(cols)))


def check(a=3.0, k=1.0):
    r = 0.7                                   # a point on the cone z = k r
    phi = math.atan2(r, k * r)
    x, y = -0.4 * a, 0.3 * a                  # a point on the sphere above (x, y)
    rho = math.sqrt(x * x + y * y + (2 * a * a - x * x - y * y))
    e_rho = math.log(_integrand(2.0, 0.6) / _integrand(1.0, 0.6)) / math.log(2)
    # f(φ) = sinᵖ φ cosᵠ φ: two log-ratios give p and q
    a1, a2, a3 = 0.3, 0.7, 1.1
    m = np.array([[math.log(math.sin(a1) / math.sin(a2)), math.log(math.cos(a1) / math.cos(a2))],
                  [math.log(math.sin(a1) / math.sin(a3)), math.log(math.cos(a1) / math.cos(a3))]])
    rhs = np.array([math.log(_integrand(1.0, a1) / _integrand(1.0, a2)), math.log(_integrand(1.0, a1) / _integrand(1.0, a3))])
    p, q = np.linalg.solve(m, rhs)
    return (phi, rho, (round(e_rho, 6), round(p, 6), round(q, 6)))
