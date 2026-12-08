"""ข้อ 25 — y″ + ω²y = F sin(mx), y(x₀) = y₀, y′(x₀) = v₀ (ω = 2, F = 3, m = 1, x₀ = π/2, y₀ = 0, v₀ = 2): y′(0).

y_p = A sin mx, A = F/(ω² − m²) = 1; y = c₁cos ωx + c₂ sin ωx + sin x with c₁ = 1, c₂ = −1 from
the data at π/2, so y′(0) = ωc₂ + Am = −1. ``check`` integrates backward with RK4 to 0.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import rk4

PARAMS = {"w": 2.0, "F": 3.0, "m": 1.0, "x0": math.pi / 2, "y0": 0.0, "v0": 2.0}
ANSWER = -1.0
VARIANTS = [{"F": 6.0}, {"y0": 1.0, "v0": 0.0}, {"w": 3.0, "m": 2.0}]
TOL = 1e-8


def solve(w=2.0, F=3.0, m=1.0, x0=math.pi / 2, y0=0.0, v0=2.0):
    a = F / (w * w - m * m)
    mat = np.array([[math.cos(w * x0), math.sin(w * x0)], [-w * math.sin(w * x0), w * math.cos(w * x0)]])
    c1, c2 = np.linalg.solve(mat, [y0 - a * math.sin(m * x0), v0 - a * m * math.cos(m * x0)])
    return float(w * c2 + a * m)


def check(w=2.0, F=3.0, m=1.0, x0=math.pi / 2, y0=0.0, v0=2.0):
    return float(rk4(lambda x, s: [s[1], F * math.sin(m * x) - w * w * s[0]], x0, [y0, v0], 0.0)[1])
