"""Theory 2 b: ความเร่งของอิเล็กตรอนในไดอิเล็กทริก. Authored numerical adaptation; see sheet metadata for conventions."""


def solve(ratio=2.0, natural=3.0, x=0.2, field=4.0, magnetic=0.5, vy=-2.0, damping=0.3, vx=1.0):
    return -(natural**2) * x - ratio * (field + magnetic * vy) - damping * vx


def check(ratio=2.0, natural=3.0, x=0.2, field=4.0, magnetic=0.5, vy=-2.0, damping=0.3, vx=1.0):
    import numpy as np

    position = np.array([x, 0.0, 0.0])
    velocity = np.array([vx, vy, 0.0])
    acceleration = (
        -(natural**2) * position
        - ratio * (np.array([field, 0.0, 0.0]) + np.cross(velocity, [0.0, 0.0, magnetic]))
        - damping * velocity
    )
    return float(acceleration[0])


PARAMS = {
    "ratio": 2.0,
    "natural": 3.0,
    "x": 0.2,
    "field": 4.0,
    "magnetic": 0.5,
    "vy": -2.0,
    "damping": 0.3,
    "vx": 1.0,
}
VARIANTS = [
    {
        "ratio": 1.4,
        "natural": 3.0,
        "x": 0.2,
        "field": 4.0,
        "magnetic": 0.5,
        "vy": -2.0,
        "damping": 0.3,
        "vx": 1.0,
    },
    {
        "ratio": 2.4,
        "natural": 3.0,
        "x": 0.2,
        "field": 4.0,
        "magnetic": 0.5,
        "vy": -2.0,
        "damping": 0.3,
        "vx": 1.0,
    },
    {
        "ratio": 3.0,
        "natural": 3.0,
        "x": 0.2,
        "field": 4.0,
        "magnetic": 0.5,
        "vy": -2.0,
        "damping": 0.3,
        "vx": 1.0,
    },
]
TOL = 1e-08
ANSWER = -8.1
