"""Theory 2 c: Ohmic total current I = n e^2 E tau w / m. Width in micrometres, current in microamperes."""

from ._graphene import E, M, simpson


def solve(n_cm2=1.0e12, field=1000.0, tau_ps=0.5, width_um=2.0):
    return n_cm2 * 1e4 * E**2 * field * tau_ps * 1e-12 * width_um * 1e-6 / M * 1e6


def check(n_cm2=1.0e12, field=1000.0, tau_ps=0.5, width_um=2.0):
    j = n_cm2 * 1e4 * E**2 * field * tau_ps * 1e-12 / M
    w = width_um * 1e-6
    return simpson(lambda y: j, -w / 2, w / 2) * 1e6


PARAMS = {"n_cm2": 1.0e12, "field": 1000.0, "tau_ps": 0.5, "width_um": 2.0}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 500.0, "tau_ps": 1.0, "width_um": 1.0},
    {"n_cm2": 5.0e11, "field": 2000.0, "tau_ps": 0.2, "width_um": 5.0},
    {"n_cm2": 3.0e12, "field": 100.0, "tau_ps": 2.0, "width_um": 0.5},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
