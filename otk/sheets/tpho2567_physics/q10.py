"""Theory 1 i: ซองแอมพลิจูดของลูกสูบหน่วง. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import exp


def solve(amplitude=0.01, damping=0.01, frequency=5.0, time=20.0):
    return amplitude * exp(-damping * frequency * time)


def check(amplitude=0.01, damping=0.01, frequency=5.0, time=20.0):
    # Integrate the envelope equation with fourth-order Runge-Kutta.
    a = amplitude
    dt = time / 2000
    f = lambda value: -damping * frequency * value
    for _ in range(2000):
        k1 = f(a)
        k2 = f(a + dt * k1 / 2)
        k3 = f(a + dt * k2 / 2)
        k4 = f(a + dt * k3)
        a += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return a


PARAMS = {"amplitude": 0.01, "damping": 0.01, "frequency": 5.0, "time": 20.0}
VARIANTS = [
    {"amplitude": 0.006999999999999999, "damping": 0.01, "frequency": 5.0, "time": 20.0},
    {"amplitude": 0.013000000000000001, "damping": 0.01, "frequency": 5.0, "time": 20.0},
    {"amplitude": 0.017, "damping": 0.01, "frequency": 5.0, "time": 20.0},
]
TOL = 1e-08
ANSWER = 0.0036787944117144234
