"""Experiment 3c: แฟกเตอร์ของสปริงต่อเนื่องในแบบจำลองอุดมคติ. Source readings or explicitly synthetic variants."""

from math import pi, tan


def _beta(ratio):
    if ratio == 0:
        return 4 / pi**2
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        x = (lo + hi) / 2
        if ratio * x * tan(x) < 1:
            lo = x
        else:
            hi = x
    return 1 / ((lo + hi) / 2) ** 2 - ratio


def solve(ratio=0.0):
    return _beta(ratio)


def check(ratio=0.0):
    # Lumped finite-element approximation to a uniform massive spring.
    import numpy as np

    n = 160
    masses = np.full(n, 1 / n)
    masses[-1] = ratio + 1 / (2 * n)
    stiffness = n * (
        np.diag([2.0] * (n - 1) + [1.0])
        + np.diag([-1.0] * (n - 1), 1)
        + np.diag([-1.0] * (n - 1), -1)
    )
    scaled = stiffness / np.sqrt(np.outer(masses, masses))
    eigenvalue = np.linalg.eigvalsh(scaled)[0]
    return float(1 / eigenvalue - ratio)


PARAMS = {"ratio": 0.0}
VARIANTS = [{"ratio": 0.1}, {"ratio": 0.5}, {"ratio": 2.0}]
TOL = 0.0001
ANSWER = 0.4052847345693511
