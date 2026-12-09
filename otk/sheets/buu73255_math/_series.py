"""Power-series solutions about 0 of r(x)y″ + p(x)y′ + q(x)y = 0 with polynomial r, p, q (coefficients low to high;
r = 1 unless given, r(0) ≠ 0).

``coefficients`` runs the recurrence Σ_k [r_k (n − k + 2)(n − k + 1)a_{n−k+2} + p_k (n − k + 1)a_{n−k+1} + q_k a_{n−k}] = 0,
solved for a_{n+2}, for the two basis solutions (a₀, a₁) = (1, 0) and (0, 1). ``coefficients_numeric`` integrates both with RK4 from 0 to ±0.5 and fits
a degree-14 polynomial (numpy) on the combined samples.
"""

import numpy as np

from otk.sheets._shared.calculus import trajectory

DEGREE = 6


def coefficients(p, q, degree=DEGREE, lead=(1.0,)):
    out = []
    for start in ((1.0, 0.0), (0.0, 1.0)):
        a = list(start) + [0.0] * (degree - 1)
        for n in range(degree - 1):
            acc = sum(rk * (n - k + 2) * (n - k + 1) * a[n - k + 2] for k, rk in enumerate(lead) if k >= 1 and n - k + 2 >= 0)
            acc += sum(pk * (n - k + 1) * a[n - k + 1] for k, pk in enumerate(p) if n - k + 1 >= 0)
            acc += sum(qk * a[n - k] for k, qk in enumerate(q) if n - k >= 0)
            a[n + 2] = -acc / (lead[0] * (n + 2) * (n + 1))
        out.append(tuple(a))
    return tuple(out)


def coefficients_numeric(p, q, degree=DEGREE, lead=(1.0,)):
    def deriv(x, s):
        rx = sum(c * x ** k for k, c in enumerate(lead))
        px = sum(c * x ** k for k, c in enumerate(p))
        qx = sum(c * x ** k for k, c in enumerate(q))
        return [s[1], (-px * s[1] - qx * s[0]) / rx]

    xs = [0.5 * np.cos(np.pi * (j + 0.5) / 40) for j in range(40)]
    out = []
    for start in ((1.0, 0.0), (0.0, 1.0)):
        right = sorted(x for x in xs if x > 0)
        left = sorted((x for x in xs if x < 0), reverse=True)
        ys = trajectory(deriv, 0.0, list(start), right, steps=200) + trajectory(deriv, 0.0, list(start), left, steps=200)
        fit = np.polynomial.polynomial.polyfit(right + left, ys, 14)
        out.append(tuple(float(c) for c in fit[: degree + 1]))
    return tuple(out)
