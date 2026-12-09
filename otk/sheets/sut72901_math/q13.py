"""ข้อ 13 — ระยะระหว่าง (−1 + √5, 1 + √3, 2 − √2) และ (√5, √3, 2): √(1 + 1 + 2) = 2. ``check``: ``numpy.linalg.norm``."""

import math

import numpy as np

PARAMS = {"p": (-1 + math.sqrt(5), 1 + math.sqrt(3), 2 - math.sqrt(2)), "q": (math.sqrt(5), math.sqrt(3), 2.0)}
ANSWER = 2.0
VARIANTS = [{"p": (0.0, 0.0, 0.0)}, {"q": (1.0, 2.0, 3.0)}, {"p": (1.0, 1.0, 1.0), "q": (2.0, 3.0, 4.0)}]
TOL = 1e-9


def solve(p=(-1 + math.sqrt(5), 1 + math.sqrt(3), 2 - math.sqrt(2)), q=(math.sqrt(5), math.sqrt(3), 2.0)):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def check(p=(-1 + math.sqrt(5), 1 + math.sqrt(3), 2 - math.sqrt(2)), q=(math.sqrt(5), math.sqrt(3), 2.0)):
    return float(np.linalg.norm(np.subtract(p, q)))
