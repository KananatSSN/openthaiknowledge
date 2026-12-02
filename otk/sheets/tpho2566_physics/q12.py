"""Theory 2 c: พารามิเตอร์ไซโคลตรอนแบบมีเครื่องหมาย. Authored numerical adaptation; see sheet metadata for conventions."""


def solve(ratio=175882000000.0, magnetic=0.002):
    return -ratio * magnetic


def check(ratio=175882000000.0, magnetic=0.002):
    import numpy as np

    acceleration = -ratio * np.cross([1.0, 0.0, 0.0], [0.0, 0.0, magnetic])
    return -float(acceleration[1])


PARAMS = {"ratio": 175882000000.0, "magnetic": 0.002}
VARIANTS = [
    {"ratio": 123117399999.99998, "magnetic": 0.002},
    {"ratio": 211058400000.0, "magnetic": 0.002},
    {"ratio": 263823000000.0, "magnetic": 0.002},
]
TOL = 1e-08
ANSWER = -351764000.0
