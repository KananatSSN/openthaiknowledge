"""Theory 2 i: hydrodynamic mean temperature rise n e^2 E^2 w^4 / (120 nu eta m) (K)."""

from ._graphene import E, M, dirichlet, trapezoid_mean


def solve(n_cm2=1.0e12, field=1.0e4, nu=0.3, width_um=2.0, eta=1.0e-6):
    w = width_um * 1e-6
    return n_cm2 * 1e4 * E**2 * field**2 * w**4 / (120 * nu * eta * M)


def check(n_cm2=1.0e12, field=1.0e4, nu=0.3, width_um=2.0, eta=1.0e-6):
    # Heating j(y) E from the parabolic flow, then -eta T'' = j E on a grid.
    n, w = n_cm2 * 1e4, width_um * 1e-6
    peak = n * E**2 * field / (2 * nu * M)
    ys, rise = dirichlet(lambda y: -peak * (w * w / 4 - y * y) * field / eta, w, n=2000)
    return trapezoid_mean(ys, rise)


PARAMS = {"n_cm2": 1.0e12, "field": 1.0e4, "nu": 0.3, "width_um": 2.0, "eta": 1.0e-6}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 5.0e3, "nu": 0.1, "width_um": 1.0, "eta": 2.0e-6},
    {"n_cm2": 5.0e11, "field": 2.0e4, "nu": 0.2, "width_um": 5.0, "eta": 5.0e-6},
    {"n_cm2": 1.0e12, "field": 1.0e4, "nu": 0.5, "width_um": 3.0, "eta": 1.0e-7},
]
TOL = 1e-5
ANSWER = solve(**PARAMS)
