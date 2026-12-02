"""Theory 2 i: ตัวคูณคงที่ในค่าคงที่เวอร์เดต์. Authored numerical adaptation; see sheet metadata for conventions."""

from math import sqrt


def solve(ratio=175882000000.0, light=300000000.0):
    return ratio / (2 * light)


def check(ratio=175882000000.0, light=300000000.0):
    # Infer the coefficient from the weak-field split at n0=sqrt(2), Δ=ω=1.
    epsilon = 1e-7
    field = epsilon / ratio
    nl = sqrt(1 + 1 / (1 - epsilon))
    nr = sqrt(1 + 1 / (1 + epsilon))
    return (nl - nr) * sqrt(2) / (2 * light * field)


PARAMS = {"ratio": 175882000000.0, "light": 300000000.0}
VARIANTS = [
    {"ratio": 123117399999.99998, "light": 300000000.0},
    {"ratio": 211058400000.0, "light": 300000000.0},
    {"ratio": 263823000000.0, "light": 300000000.0},
]
TOL = 1e-05
ANSWER = 293.13666666666666
