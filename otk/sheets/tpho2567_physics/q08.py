"""Theory 1 g: งานที่แก้ด้วยความดันไดนามิก. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import sqrt, log, pi
from ._piston import integral
from ._piston import KB


def solve(particles=1e20, temperature=300.0, expansion=2.0, mass_ratio=0.0001):
    return (
        particles
        * KB
        * temperature
        * log(expansion)
        * (1 - 8 / 3 * sqrt(log(expansion) / pi) * sqrt(mass_ratio))
    )


def check(particles=1e20, temperature=300.0, expansion=2.0, mass_ratio=0.0001):
    # t=sqrt(log(x/a)) regularizes the integral at release.
    upper = sqrt(log(expansion))
    return (
        particles
        * KB
        * temperature
        * integral(lambda t: 2 * t * (1 - 4 / sqrt(pi) * sqrt(mass_ratio) * t), 0, upper)
    )


PARAMS = {"particles": 1e20, "temperature": 300.0, "expansion": 2.0, "mass_ratio": 0.0001}
VARIANTS = [
    {
        "particles": 6.999999999999999e19,
        "temperature": 300.0,
        "expansion": 2.0,
        "mass_ratio": 0.0001,
    },
    {"particles": 1.3e20, "temperature": 300.0, "expansion": 2.0, "mass_ratio": 0.0001},
    {"particles": 1.7e20, "temperature": 300.0, "expansion": 2.0, "mass_ratio": 0.0001},
]
TOL = 1e-08
ANSWER = 0.2833684837300569
