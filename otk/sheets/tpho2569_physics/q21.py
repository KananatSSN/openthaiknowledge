"""Theory 3 d: at theta = 0 (wing 1 up) with v > omega l, the transverse speed is
largest at the upper tip (v + omega l) and smallest along the vertical wings at the
lower tip (v - omega l); the generator asks for their ratio.
"""

from math import pi

from ._boomerang import transverse


def solve(v=20.0, omega=60.0, length=0.15):
    return (v + omega * length) / (v - omega * length)


def check(v=20.0, omega=60.0, length=0.15):
    # Scan the upper wing (theta = 0) and the lower wing (theta = pi) strip by strip.
    upper = [abs(transverse(v, omega, 0.0, length * i / 200)) for i in range(201)]
    lower = [abs(transverse(v, omega, pi, length * i / 200)) for i in range(201)]
    return max(upper) / min(lower)


PARAMS = {"v": 20.0, "omega": 60.0, "length": 0.15}
VARIANTS = [
    {"v": 15.0, "omega": 50.0, "length": 0.12},
    {"v": 25.0, "omega": 80.0, "length": 0.2},
    {"v": 12.0, "omega": 40.0, "length": 0.1},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
