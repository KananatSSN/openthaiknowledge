"""Theory 1 d: ตำแหน่งสมดุลลูกสูบแนวดิ่ง. Numerical adaptation; source model assumptions stated in sheet metadata."""

from ._piston import KB


def solve(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    return particles * KB * temperature / (mass * gravity)


def check(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    lo, hi = 1e-9, 1000.0
    for _ in range(100):
        x = (lo + hi) / 2
        if mass * gravity - particles * KB * temperature / x < 0:
            lo = x
        else:
            hi = x
    return (lo + hi) / 2


PARAMS = {"particles": 1e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8}
VARIANTS = [
    {"particles": 6.999999999999999e19, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.3e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.7e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
]
TOL = 1e-08
ANSWER = 0.42244897959183675
