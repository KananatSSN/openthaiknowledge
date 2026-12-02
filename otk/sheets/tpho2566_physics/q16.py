"""Theory 2 g: แยกแสงเชิงเส้นเป็นโหมดวงกลม. Authored numerical adaptation; see sheet metadata for conventions."""


def solve(amplitude=6.0):
    return amplitude / 2


def check(amplitude=6.0):
    import numpy as np

    left, right = np.linalg.solve([[1.0, 1.0], [1.0, -1.0]], [amplitude, 0.0])
    assert abs(left - right) < 1e-12
    return float(left)


PARAMS = {"amplitude": 6.0}
VARIANTS = [{"amplitude": 4.199999999999999}, {"amplitude": 7.199999999999999}, {"amplitude": 9.0}]
TOL = 1e-08
ANSWER = 3.0
