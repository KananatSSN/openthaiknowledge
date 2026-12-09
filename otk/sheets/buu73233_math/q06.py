"""ข้อ 6 — ระยะระหว่าง z = x + 2y + 1 และ 3x + 6y − 3z = 4: both have normal (1, 2, −1): x + 2y − z = −1 and x + 2y − z = 4/3, so the
distance is |4/3 + 1|/√6 = 7√6/18.

The answer is 7√6/18. ``check`` takes a point on the first plane and finds the nearest point of the second by least squares.
"""

import math

import numpy as np

PARAMS = {"c": 4.0}
ANSWER = 7 * math.sqrt(6) / 18
VARIANTS = [{"c": -3.0}, {"c": 0.0}, {"c": 12.0}]
TOL = 1e-9


def solve(c=4.0):
    return abs(c / 3 + 1) / math.sqrt(6)


def check(c=4.0):
    p = np.array([0.0, 0.0, 1.0])                           # on z = x + 2y + 1
    n = np.array([3.0, 6.0, -3.0])
    t = (c - n @ p) / (n @ n)                              # the foot p + t n lies on 3x + 6y − 3z = c
    return float(np.linalg.norm(t * n))
