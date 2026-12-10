"""Exponents of x²y″ + b x y′ + c y = 0 found numerically, without the indicial equation.

With t = ln x the equation has constant coefficients, so y sampled at x = eᵗ on an even grid in t obeys a two-term
linear recurrence; its roots z give the exponents λ = ln z / Δt (numpy). Used by the checks of Cauchy–Euler items.
"""

import cmath
import math

import numpy as np

from otk.sheets._shared.calculus import trajectory


def exponents(b, c, dt=0.05, count=12):
    xs = [math.exp(j * dt) for j in range(count)]
    ys = trajectory(lambda x, s: [s[1], -(b * x * s[1] + c * s[0]) / (x * x)], 1.0, [1.0, 0.3], xs, steps=800)
    m = np.array([[ys[j + 1], ys[j]] for j in range(count - 2)])
    (p, q), *_ = np.linalg.lstsq(m, np.array(ys[2:]), rcond=None)
    return [cmath.log(complex(z)) / dt for z in np.roots([1.0, -p, -q])]
