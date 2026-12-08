"""Theory 2 f: hydrodynamic current per width I/w = n e^2 E w^2 / (12 nu m) (A/m)."""

from ._graphene import E, M, simpson


def solve(n_cm2=1.0e12, field=1000.0, nu=0.3, width_um=0.5):
    w = width_um * 1e-6
    return n_cm2 * 1e4 * E**2 * field * w * w / (12 * nu * M)


def check(n_cm2=1.0e12, field=1000.0, nu=0.3, width_um=0.5):
    n, w = n_cm2 * 1e4, width_um * 1e-6
    peak = n * E**2 * field / (2 * nu * M)
    return simpson(lambda y: peak * (w * w / 4 - y * y), -w / 2, w / 2) / w


PARAMS = {"n_cm2": 1.0e12, "field": 1000.0, "nu": 0.3, "width_um": 0.5}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 500.0, "nu": 0.1, "width_um": 1.0},
    {"n_cm2": 5.0e11, "field": 2000.0, "nu": 0.2, "width_um": 0.4},
    {"n_cm2": 1.0e12, "field": 100.0, "nu": 0.5, "width_um": 2.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
