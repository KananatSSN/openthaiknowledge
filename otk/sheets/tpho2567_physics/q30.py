"""Theory 3 i: ความสูงภูเขาสูงสุด H=beta Ry/(A mp g) เมื่อกำหนด beta. km."""

from ._matter import EV, MP, RY_EV


def solve(beta=0.0072, mass_number=60, gravity=9.8):
    return beta * RY_EV * EV / (mass_number * MP * gravity) / 1000


def check(beta=0.0072, mass_number=60, gravity=9.8):
    # Bisection on the lift energy A mp g H = beta Ry.
    target = beta * RY_EV * EV
    lo, hi = 0.0, 1e9
    for _ in range(200):
        mid = (lo + hi) / 2
        if mass_number * MP * gravity * mid < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2 / 1000


PARAMS = {"beta": 0.0072, "mass_number": 60, "gravity": 9.8}
VARIANTS = [
    {"beta": 0.01, "mass_number": 60, "gravity": 3.7},
    {"beta": 0.005, "mass_number": 28, "gravity": 9.8},
    {"beta": 0.02, "mass_number": 100, "gravity": 1.6},
]
TOL = 1e-10
ANSWER = solve(**PARAMS)
