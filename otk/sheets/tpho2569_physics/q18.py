"""Theory 3 a: I = M l^2 (beta^2 + 4) / 12 for four plates of length l and width beta l. Mass g, l cm, I in kg m^2."""

from ._boomerang import inertia


def solve(mass_g=100.0, length_cm=15.0, beta=0.2):
    mass, length = mass_g / 1000, length_cm / 100
    return mass * length**2 * (beta**2 + 4) / 12


def check(mass_g=100.0, length_cm=15.0, beta=0.2):
    return inertia(mass_g / 1000, length_cm / 100, beta)


PARAMS = {"mass_g": 100.0, "length_cm": 15.0, "beta": 0.2}
VARIANTS = [
    {"mass_g": 80.0, "length_cm": 12.0, "beta": 0.25},
    {"mass_g": 150.0, "length_cm": 20.0, "beta": 0.15},
    {"mass_g": 60.0, "length_cm": 10.0, "beta": 0.3},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
