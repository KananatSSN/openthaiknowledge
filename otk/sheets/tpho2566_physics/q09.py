"""Theory 1 i: สัมประสิทธิ์ความต้านทานการกลิ้ง. SI units; numerical adaptation of a symbolic source part."""


def solve(radius=0.3, depth=0.001, offset=0.01, eta=0.4):
    return eta * offset / ((2 - eta) * (radius - depth))


def check(radius=0.3, depth=0.001, offset=0.01, eta=0.4):
    # Unknowns: Nfront/W, Nrear/W, f/W; vertical and torque balance.
    import numpy as np

    return float(
        np.linalg.solve(
            [[1, 1, 0], [-(1 - eta), 1, 0], [offset, -offset, -(radius - depth)]], [1, 0, 0]
        )[2]
    )


PARAMS = {"radius": 0.3, "depth": 0.001, "offset": 0.01, "eta": 0.4}
VARIANTS = [
    {"radius": 0.15, "depth": 0.001, "offset": 0.01, "eta": 0.4},
    {"radius": 0.44999999999999996, "depth": 0.001, "offset": 0.01, "eta": 0.4},
    {"radius": 0.6, "depth": 0.001, "offset": 0.01, "eta": 0.4},
]
TOL = 1e-08

ANSWER = 0.008361204013377926
