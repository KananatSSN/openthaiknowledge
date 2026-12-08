"""Theory 3 j: ความสูงภูเขาสูงสุดจากความร้อนแฝงหลอมเหลว ผ่าน beta. km."""

from ._matter import EV, MP, RY_EV


def solve(latent_kj=156.0, mass_number=60, gravity=9.8):
    beta = latent_kj * 1000 * mass_number * MP / (RY_EV * EV)
    return beta * RY_EV * EV / (mass_number * MP * gravity) / 1000


def check(latent_kj=156.0, mass_number=60, gravity=9.8):
    # The molecule mass and Ry cancel: m g H = m L per unit mass, so H = L/g.
    return latent_kj * 1000 / gravity / 1000


PARAMS = {"latent_kj": 156.0, "mass_number": 60, "gravity": 9.8}
VARIANTS = [
    {"latent_kj": 200.0, "mass_number": 60, "gravity": 3.7},
    {"latent_kj": 400.0, "mass_number": 28, "gravity": 9.8},
    {"latent_kj": 100.0, "mass_number": 100, "gravity": 1.6},
]
TOL = 1e-12
ANSWER = solve(**PARAMS)
