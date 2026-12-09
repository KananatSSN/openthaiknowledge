"""ข้อ 10 — L{e^{αt}sinh βt + cos(ωt − φ)} (α = 4, β = 5, ω = 2, φ = 3) from the table:
β/((s − α)² − β²) + (s cos φ + ω sin φ)/(s² + ω²) = 5/((s − 4)² − 25) + (s cos 3 + 2 sin 3)/(s² + 4).

The answer is F at s = α + β + 1, + 2, + 3. ``check`` integrates numerically.
"""

import math

from ._lap import transform

PARAMS = {"alpha": 4.0, "beta": 5.0, "w": 2.0, "phi": 3.0}
VARIANTS = [{"alpha": 0.0}, {"beta": 1.0}, {"w": 1.0, "phi": 0.5}]
TOL = 1e-8


def _points(alpha, beta):
    return tuple(alpha + abs(beta) + k for k in (1.0, 2.0, 3.0))


def solve(alpha=4.0, beta=5.0, w=2.0, phi=3.0):
    return tuple(beta / ((s - alpha) ** 2 - beta ** 2) + (s * math.cos(phi) + w * math.sin(phi)) / (s * s + w * w)
                 for s in _points(alpha, beta))


def check(alpha=4.0, beta=5.0, w=2.0, phi=3.0):
    def f(t):
        return math.exp(alpha * t) * math.sinh(beta * t) + math.cos(w * t - phi)

    return tuple(transform(f, s) for s in _points(alpha, beta))


ANSWER = tuple(5 / ((s - 4) ** 2 - 25) + (s * math.cos(3) + 2 * math.sin(3)) / (s * s + 4) for s in (10.0, 11.0, 12.0))
