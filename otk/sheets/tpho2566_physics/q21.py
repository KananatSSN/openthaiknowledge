"""Theory 2 k: มุมหมุนจากค่าคงที่เวอร์เดต์. Authored numerical adaptation; see sheet metadata for conventions."""

from math import pi, cos, sin, atan2


def solve(verdet=7.415, length=0.1, magnetic=0.005):
    return verdet * length * magnetic * 180 / pi


def check(verdet=7.415, length=0.1, magnetic=0.005):
    phase = 2 * verdet * length * magnetic
    ex = (1 + cos(phase)) / 2
    ey = sin(phase) / 2
    return atan2(ey, ex) * 180 / pi


PARAMS = {"verdet": 7.415, "length": 0.1, "magnetic": 0.005}
VARIANTS = [
    {"verdet": 5.1905, "length": 0.1, "magnetic": 0.005},
    {"verdet": 8.898, "length": 0.1, "magnetic": 0.005},
    {"verdet": 11.1225, "length": 0.1, "magnetic": 0.005},
]
TOL = 1e-08
ANSWER = 0.21242410254475272
