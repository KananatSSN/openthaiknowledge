"""Theory 1 h: แรงรองรับส่วนหน้าของล้อ. SI units; numerical adaptation of a symbolic source part."""


def solve(weight=1000.0, eta=0.4):
    return weight / (2 - eta)


def check(weight=1000.0, eta=0.4):
    # Solve vertical balance and Nrear=(1-eta)Nfront.
    import numpy as np

    return float(np.linalg.solve([[1, 1], [-(1 - eta), 1]], [weight, 0])[0])


PARAMS = {"weight": 1000.0, "eta": 0.4}
VARIANTS = [
    {"weight": 500.0, "eta": 0.4},
    {"weight": 1500.0, "eta": 0.4},
    {"weight": 2000.0, "eta": 0.4},
]
TOL = 1e-08

ANSWER = 625.0
