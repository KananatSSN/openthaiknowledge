"""Theory 2 d: hydrodynamic j(y) = n e^2 E (w^2/4 - y^2) / (2 nu m) (A/m). Width and y in micrometres."""

from ._graphene import E, M, dirichlet


def solve(n_cm2=1.0e12, field=1000.0, nu=0.3, width_um=0.5, y_um=0.1):
    w, y = width_um * 1e-6, y_um * 1e-6
    return n_cm2 * 1e4 * E**2 * field * (w * w / 4 - y * y) / (2 * nu * M)


def check(n_cm2=1.0e12, field=1000.0, nu=0.3, width_um=0.5, y_um=0.1):
    # nu Pi'' = n e E with Pi(+-w/2) = 0, solved on a grid; j = -(e/m) Pi.
    n, w = n_cm2 * 1e4, width_um * 1e-6
    ys, momentum = dirichlet(lambda y: n * E * field / nu, w, n=1000)
    step = w / 1000
    i = round((y_um * 1e-6 + w / 2) / step)
    return -(E / M) * momentum[i]


PARAMS = {"n_cm2": 1.0e12, "field": 1000.0, "nu": 0.3, "width_um": 0.5, "y_um": 0.1}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 500.0, "nu": 0.1, "width_um": 1.0, "y_um": 0.0},
    {"n_cm2": 5.0e11, "field": 2000.0, "nu": 0.2, "width_um": 0.4, "y_um": -0.1},
    {"n_cm2": 1.0e12, "field": 100.0, "nu": 0.5, "width_um": 2.0, "y_um": 0.5},
]
TOL = 1e-6
ANSWER = solve(**PARAMS)
