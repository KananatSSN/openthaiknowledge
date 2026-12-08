"""Theory 2 a: Ohmic current density per width j = n e^2 E tau / m (A/m). n in cm^-2, tau in ps."""

from ._graphene import E, M


def solve(n_cm2=1.0e12, field=1000.0, tau_ps=0.5):
    return n_cm2 * 1e4 * E**2 * field * tau_ps * 1e-12 / M


def check(n_cm2=1.0e12, field=1000.0, tau_ps=0.5):
    # Relax dPi/dt = -n e E - Pi/tau to its steady state, then j = -(e/m) Pi.
    n, tau = n_cm2 * 1e4, tau_ps * 1e-12
    dt, momentum = tau / 200, 0.0
    for _ in range(20000):
        momentum += dt * (-n * E * field - momentum / tau)
    return -(E / M) * momentum


PARAMS = {"n_cm2": 1.0e12, "field": 1000.0, "tau_ps": 0.5}
VARIANTS = [
    {"n_cm2": 2.0e12, "field": 500.0, "tau_ps": 1.0},
    {"n_cm2": 5.0e11, "field": 2000.0, "tau_ps": 0.2},
    {"n_cm2": 3.0e12, "field": 100.0, "tau_ps": 2.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
