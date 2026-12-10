"""ข้อ 17 — ระบบ x′ + x − y′ + y = 0, x′ + y′ + 2y = 0, x(0) = x₀, y(0) = y₀ (0, 1) by Laplace:
(s + 1)X − (s − 1)Y = x₀ − y₀, sX + (s + 2)Y = x₀ + y₀, determinant 2(s² + s + 1), so
X = (x₀s + (x₀ − 3y₀)/2)/(s² + s + 1), Y = (y₀s + (x₀ + y₀)/2)/(s² + s + 1):
x = −√3 e^{−t/2} sin(√3t/2), y = e^{−t/2} cos(√3t/2).

The answer is ((λ, ω), x's (cos, sin) coefficients, y's) for e^{λt}(C cos ωt + S sin ωt):
((−1/2, √3/2), (0, −√3), (1, 0)). ``check`` solves for x′, y′, takes numpy's eigenvalues, integrates with RK4 and fits.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import inverse_laplace_quadratic, project, rk4, sample

PARAMS = {"x0": 0.0, "y0": 1.0}
ANSWER = ((-0.5, math.sqrt(3) / 2), (0.0, -math.sqrt(3)), (1.0, 0.0))
VARIANTS = [{"x0": 1.0}, {"y0": 0.0, "x0": 2.0}, {"x0": -1.0, "y0": 2.0}]
TOL = 1e-6
# x′ − y′ = −x − y and x′ + y′ = −2y give x′ = (−x − 3y)/2, y′ = (x − y)/2
MATRIX = ((-0.5, -1.5), (0.5, -0.5))


def solve(x0=0.0, y0=1.0):
    lam, omega, cx, sx = inverse_laplace_quadratic(x0, (x0 - 3 * y0) / 2, 1.0, 1.0)
    _, _, cy, sy = inverse_laplace_quadratic(y0, (x0 + y0) / 2, 1.0, 1.0)
    return ((lam, omega), (cx, sx), (cy, sy))


def check(x0=0.0, y0=1.0):
    z = max(np.linalg.eigvals(np.array(MATRIX)), key=lambda v: v.imag)
    lam, omega = float(z.real), float(z.imag)
    ts = sample(0.0, 2.0)
    (a, b), (c, d) = MATRIX
    state, xs, ys, t0 = [x0, y0], [], [], 0.0
    for t in ts:
        if t > t0:
            state = rk4(lambda _, s: [a * s[0] + b * s[1], c * s[0] + d * s[1]], t0, state, t, steps=200)
        xs.append(float(state[0]))
        ys.append(float(state[1]))
        t0 = t
    basis = [lambda t: math.exp(lam * t) * math.cos(omega * t), lambda t: math.exp(lam * t) * math.sin(omega * t)]
    return ((lam, omega), project(ts, xs, basis), project(ts, ys, basis))
