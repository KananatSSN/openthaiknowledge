"""ข้อ 11.3 — φ(x + mπ) = (−1)^m φ(x) (m = 1: φ(x + π) = −φ(x)), since cos and sin change sign over π.

A "show that" item; the answer records the scalar s with φ(x + mπ) = sφ(x). ``check`` fits s by least squares over sample x (numpy).
"""

import math

import numpy as np

PARAMS = {"m": 1}
ANSWER = -1.0
VARIANTS = [{"m": 2}, {"m": 3}, {"m": -1}]
TOL = 1e-12
NOTE = "A 'show that' item; recorded as the scalar s in φ(x + π) = sφ(x)."


def solve(m=1):
    return float((-1) ** m)


def check(m=1):
    def phi(x):
        return np.array([[math.cos(x), math.sin(x)], [-math.sin(x), math.cos(x)]])

    a = np.concatenate([phi(x).ravel() for x in (0.3, 1.1, 2.7)])
    b = np.concatenate([phi(x + m * math.pi).ravel() for x in (0.3, 1.1, 2.7)])
    return float(a @ b / (a @ a))
