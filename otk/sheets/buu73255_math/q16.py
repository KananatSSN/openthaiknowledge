"""ข้อ 16 — ระบบ x′ = ax + by, y′ = cx + dy (2, 1, 3, 4), x(0) = 1, y(0) = 0 by Laplace: the denominator
(s − a)(s − d) − bc = (s − 5)(s − 1), and partial fractions give x = (e^{5t} + 3eᵗ)/4, y = 3(e^{5t} − eᵗ)/4.

The answer is ((λ₁, λ₂), x's coefficients on (e^{λ₁t}, e^{λ₂t}), y's), λ₁ > λ₂: ((5, 1), (1/4, 3/4), (3/4, −3/4)).
``solve`` takes residues of X = (s − d)/D, Y = c/D; ``check`` takes numpy's eigenvalues, integrates with RK4 and fits.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import project, rk4, sample

PARAMS = {"a": 2.0, "b": 1.0, "c": 3.0, "d": 4.0}
ANSWER = ((5.0, 1.0), (0.25, 0.75), (0.75, -0.75))
VARIANTS = [{"b": 2.0}, {"a": 1.0, "c": 2.0}, {"d": -1.0, "c": 4.0}]
TOL = 1e-6


def solve(a=2.0, b=1.0, c=3.0, d=4.0):
    tr, det = a + d, a * d - b * c
    root = math.sqrt(tr * tr / 4 - det)
    l1, l2 = tr / 2 + root, tr / 2 - root
    # X(s) = (s − d)/((s − l1)(s − l2)), Y(s) = c/((s − l1)(s − l2))
    x = ((l1 - d) / (l1 - l2), (l2 - d) / (l2 - l1))
    y = (c / (l1 - l2), c / (l2 - l1))
    return ((l1, l2), x, y)


def check(a=2.0, b=1.0, c=3.0, d=4.0):
    lams = sorted((float(v.real) for v in np.linalg.eigvals(np.array([[a, b], [c, d]]))), reverse=True)
    ts = sample(0.0, 0.5)
    state, xs, ys = [1.0, 0.0], [], []
    for t0, t1 in zip([0.0] + ts[:-1], ts):
        if t1 > t0:
            state = rk4(lambda t, s: [a * s[0] + b * s[1], c * s[0] + d * s[1]], t0, state, t1, steps=200)
        xs.append(float(state[0]))
        ys.append(float(state[1]))
    basis = [lambda t, lam=lam: math.exp(lam * t) for lam in lams]
    return (tuple(lams), project(ts, xs, basis), project(ts, ys, basis))
