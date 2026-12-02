"""Theory 2 a: องค์ประกอบสนามของโพลาไรซ์วงกลมซ้าย. Authored numerical adaptation; see sheet metadata for conventions."""

from math import sin, pi
from cmath import exp


def solve(amplitude=4.0, fraction=0.16666666666666666):
    return -amplitude * sin(2 * pi * fraction)


def check(amplitude=4.0, fraction=0.16666666666666666):
    return (amplitude * exp(-2j * pi * fraction)).imag


PARAMS = {"amplitude": 4.0, "fraction": 0.16666666666666666}
VARIANTS = [
    {"amplitude": 2.8, "fraction": 0.16666666666666666},
    {"amplitude": 4.8, "fraction": 0.16666666666666666},
    {"amplitude": 6.0, "fraction": 0.16666666666666666},
]
TOL = 1e-08
ANSWER = -3.4641016151377544
