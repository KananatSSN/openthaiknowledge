"""ข้อ 1–5 — บริเวณที่ปิดล้อมด้วย x − y = 0, x + y = c, x = c (c = 4). ข้อ 1: จุดตัดของ x = y กับ x + y = c คือ (c/2, c/2) = (2, 2).

``check`` solves the 2×2 linear system with numpy.
"""

import numpy as np

PARAMS = {"c": 4.0}
ANSWER = (2.0, 2.0)
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": -4.0}]


def solve(c=4.0):
    return (c / 2, c / 2)


def check(c=4.0):
    x, y = np.linalg.solve(np.array([[1.0, -1.0], [1.0, 1.0]]), np.array([0.0, c]))
    return (float(x), float(y))
