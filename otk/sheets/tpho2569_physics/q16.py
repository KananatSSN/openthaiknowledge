"""Theory 2 h: Ohmic mean temperature rise n e^2 E^2 tau w^2 / (12 eta m) (K). eta in W/K."""

from ._graphene import E, M, dirichlet, trapezoid_mean


def solve(n_cm2=1.0e12, field=1.0e4, tau_ps=0.5, width_um=2.0, eta=1.0e-6):
    w = width_um * 1e-6
    return n_cm2 * 1e4 * E**2 * field**2 * tau_ps * 1e-12 * w * w / (12 * eta * M)


def check(n_cm2=1.0e12, field=1.0e4, tau_ps=0.5, width_um=2.0, eta=1.0e-6):
    # -eta T'' = j E with T = T0 at the edges; solve for T - T0 and average it.
    heating = n_cm2 * 1e4 * E**2 * field**2 * tau_ps * 1e-12 / M
    ys, rise = dirichlet(lambda y: -heating / eta, width_um * 1e-6, n=1000)
    return trapezoid_mean(ys, rise)


PARAMS = {"n_cm2": 1.0e12, "field": 1.0e4, "tau_ps": 0.5, "width_um": 2.0, "eta": 1.0e-6}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 5.0e3, "tau_ps": 1.0, "width_um": 1.0, "eta": 2.0e-6},
    {"n_cm2": 5.0e11, "field": 2.0e4, "tau_ps": 0.2, "width_um": 5.0, "eta": 5.0e-6},
    {"n_cm2": 1.0e12, "field": 1.0e4, "tau_ps": 2.0, "width_um": 0.5, "eta": 1.0e-7},
]
TOL = 1e-5
ANSWER = solve(**PARAMS)
