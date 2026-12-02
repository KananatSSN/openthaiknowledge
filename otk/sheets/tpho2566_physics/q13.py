"""Theory 2 d: ดัชนีหักเหของโหมดวงกลมซ้าย. Authored numerical adaptation; see sheet metadata for conventions."""

from math import sqrt


def solve(strength=4e20, detuning=1e21, magnetic=1e20):
    return sqrt(1 + strength / (detuning - magnetic))


def check(strength=4e20, detuning=1e21, magnetic=1e20):
    import numpy as np

    x, y = np.linalg.solve([[detuning, -magnetic], [-magnetic, detuning]], [-1.0, -1.0])
    assert abs(x - y) < 1e-30
    return sqrt(1 - strength * x)


PARAMS = {"strength": 4e20, "detuning": 1e21, "magnetic": 1e20}
VARIANTS = [
    {"strength": 2.7999999999999997e20, "detuning": 1e21, "magnetic": 1e20},
    {"strength": 4.8e20, "detuning": 1e21, "magnetic": 1e20},
    {"strength": 6e20, "detuning": 1e21, "magnetic": 1e20},
]
TOL = 1e-08
ANSWER = 1.2018504251546631
