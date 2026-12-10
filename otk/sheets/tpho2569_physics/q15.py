"""Theory 2 g: viscosity from the slope of sigma against w^2 through the origin.

sigma in (kilo-ohm)^-1 = 1e-3 S, w^2 in square micrometres; the source reads
sigma = 1.9 (kOhm)^-1 at w^2 = 0.25 um^2, slope 7.6, nu ~ 0.3 m^2/s.
"""

from ._graphene import E, M, simpson, bisect


def solve(n_cm2=1.0e12, sigma_kohm=1.9, width2_um2=0.25):
    slope = sigma_kohm * 1e-3 / (width2_um2 * 1e-12)  # S per m^2
    return n_cm2 * 1e4 * E**2 / (12 * M * slope)


def check(n_cm2=1.0e12, sigma_kohm=1.9, width2_um2=0.25):
    # Find nu whose integrated parabolic flow gives the measured sigma = (I/w)/E.
    n, w = n_cm2 * 1e4, (width2_um2 * 1e-12) ** 0.5

    def sigma(nu):
        peak = n * E**2 / (2 * nu * M)  # per unit field
        return simpson(lambda y: peak * (w * w / 4 - y * y), -w / 2, w / 2) / w

    target = sigma_kohm * 1e-3
    return bisect(lambda nu: sigma(nu) - target, 1e-4, 1e3)


PARAMS = {"n_cm2": 1.0e12, "sigma_kohm": 1.9, "width2_um2": 0.25}
VARIANTS = [
    {"n_cm2": 2.0e12, "sigma_kohm": 3.0, "width2_um2": 0.4},
    {"n_cm2": 5.0e11, "sigma_kohm": 0.8, "width2_um2": 0.2},
    {"n_cm2": 1.0e12, "sigma_kohm": 2.5, "width2_um2": 0.5},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
