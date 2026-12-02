"""Theory 1 j: ตำแหน่งลูกสูบหลังการหน่วงเป็นเวลานาน. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import log
from ._piston import KB


def solve(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    return particles * KB * temperature / (mass * gravity)


def check(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    # Minimize the convex effective potential, not the oscillation formula.
    thermal = particles * KB * temperature
    energy = lambda x: mass * gravity * x - thermal * log(x)
    lo, hi = 1e-10, 4 * thermal / (mass * gravity)
    for _ in range(150):
        left = (2 * lo + hi) / 3
        right = (lo + 2 * hi) / 3
        if energy(left) < energy(right):
            hi = right
        else:
            lo = left
    return (lo + hi) / 2


PARAMS = {"particles": 1e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8}
VARIANTS = [
    {"particles": 6.999999999999999e19, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.3e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.7e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
]
TOL = 1e-06
ANSWER = 0.42244897959183675
