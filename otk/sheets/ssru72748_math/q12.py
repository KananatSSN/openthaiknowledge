"""ข้อ 11.2 — Ker φ for φ(x) = R(kx) (k = 1, the printed rotation): R(kx) = I iff kx ∈ 2πZ: Ker φ = ⟨2π/k⟩ = {2nπ}.

The answer is the kernel's positive generator. ``check`` scans for the first x > 0 where ‖R(kx) − I‖ dips to zero and refines it by
golden-section search.
"""

import math

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = 2 * math.pi
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-7


def solve(k=1.0):
    return 2 * math.pi / abs(k)


def check(k=1.0):
    def gap(x):
        M = np.array([[math.cos(k * x), math.sin(k * x)], [-math.sin(k * x), math.cos(k * x)]])
        return float(np.linalg.norm(M - np.eye(2)))

    step = 0.01 / abs(k)
    x = step
    while not (gap(x) < gap(x - step) and gap(x) <= gap(x + step) and gap(x) < 0.05):
        x += step
    lo, hi = x - step, x + step
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if gap(a) < gap(b) else (a, hi)
    return (lo + hi) / 2
