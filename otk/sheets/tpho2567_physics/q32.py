"""Theory 3 k: H/a0 ในรูปค่าคงตัวสากลเมื่อดาวเคราะห์เป็นผลึกเดียวกัน."""

from math import pi

from ._matter import A0, E, EPS0, G, MP


def solve(beta=0.0072, factor=3.79, total_mass_number=3.59e51, mass_number=60):
    return (
        (6 / pi) ** (2 / 3)
        / (8 * pi)
        * beta
        * factor**2
        / (total_mass_number ** (1 / 3) * mass_number ** (5 / 3))
        * E**2
        / (EPS0 * G * MP**2)
    )


def check(beta=0.0072, factor=3.79, total_mass_number=3.59e51, mass_number=60):
    # Build the planet: mass, crystal density, radius, g; then H from beta Ry.
    mass = total_mass_number * MP
    density = mass_number * MP / (2 * factor * A0) ** 3
    radius = (3 * mass / (4 * pi * density)) ** (1 / 3)
    gravity = G * mass / radius**2
    rydberg = E**2 / (8 * pi * EPS0 * A0)
    height = beta * rydberg / (mass_number * MP * gravity)
    return height / A0


PARAMS = {"beta": 0.0072, "factor": 3.79, "total_mass_number": 3.59e51, "mass_number": 60}
VARIANTS = [
    {"beta": 0.01, "factor": 3.0, "total_mass_number": 3.8e50, "mass_number": 60},
    {"beta": 0.005, "factor": 2.5, "total_mass_number": 1e51, "mass_number": 28},
    {"beta": 0.02, "factor": 4.0, "total_mass_number": 5e52, "mass_number": 100},
]
TOL = 1e-10
ANSWER = solve(**PARAMS)
