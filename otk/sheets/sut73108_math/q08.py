"""ข้อ 8 — h(x, y, z) เมื่อ ρ³ cos φ sin φ dρ dφ dθ = h dV.

ρ³ cos φ sin φ = (ρ cos φ)·ρ² sin φ = z·(ρ² sin φ), so h = z. Generalised to
ρ^{n} cos φ sin φ: h = z ρ^{n−3}; the answer is the exponents of (z, ρ): (1, n − 3) = (1, 0).

``check`` divides the integrand by the Jacobian ρ² sin φ at sample points and reads the
exponents off ratios.
"""

import math

PARAMS = {"n": 3}
ANSWER = (1, 0)
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 2}]
TOL = 1e-9


def solve(n=3):
    return (1, n - 3)


def check(n=3):
    def h(rho, phi):
        return rho ** n * math.cos(phi) * math.sin(phi) / (rho * rho * math.sin(phi))

    def z(rho, phi):
        return rho * math.cos(phi)

    # h = z^a ρ^b: compare two points with equal ρ (fixes a), then equal z/ρ (fixes a + b).
    a = math.log(h(1.0, 0.4) / h(1.0, 1.1)) / math.log(z(1.0, 0.4) / z(1.0, 1.1))
    total = math.log(h(2.0, 0.4) / h(1.0, 0.4)) / math.log(2.0)
    return (round(a, 12), round(total - a, 12))
