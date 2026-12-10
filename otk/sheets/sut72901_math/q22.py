"""ข้อ 22 — |u × v| = |u||v| sin θ = 2·4·sin(π/6) = 4. ``check`` builds such vectors and uses ``numpy.cross``."""

import math

import numpy as np

PARAMS = {"a": 2.0, "b": 4.0, "theta": math.pi / 6}
ANSWER = 4.0
VARIANTS = [{"theta": math.pi / 2}, {"a": 1.0}, {"b": 3.0, "theta": 2.0}]
TOL = 1e-9


def solve(a=2.0, b=4.0, theta=math.pi / 6):
    return a * b * math.sin(theta)


def check(a=2.0, b=4.0, theta=math.pi / 6):
    u = np.array([a, 0.0, 0.0])
    v = b * np.array([math.cos(theta), math.sin(theta), 0.0])
    return float(np.linalg.norm(np.cross(u, v)))
