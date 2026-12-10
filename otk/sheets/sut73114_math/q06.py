"""ข้อ 6–10 — ภายในวงกลม x² + y² − k y = 0 และภายนอก x² + y² = R² (k = 8, R² = 16). ข้อ 6: จุดศูนย์กลาง (0, k/2) = (0, 4).

``check`` takes three points on the circle and solves for the circumcentre.
"""

import math

import numpy as np

PARAMS = {"k": 8.0}
ANSWER = (0.0, 4.0)
VARIANTS = [{"k": 4.0}, {"k": 10.0}, {"k": -6.0}]


def solve(k=8.0):
    return (0.0, k / 2)


def check(k=8.0):
    def on_circle(x):  # upper intersection with the vertical line at x
        return k / 2 + math.sqrt(k * k / 4 - x * x)

    pts = [(x, on_circle(x)) for x in (-0.3 * abs(k), 0.1 * abs(k), 0.4 * abs(k))]
    (x1, y1), (x2, y2), (x3, y3) = pts
    a = np.array([[x2 - x1, y2 - y1], [x3 - x1, y3 - y1]])
    b = 0.5 * np.array([x2 ** 2 - x1 ** 2 + y2 ** 2 - y1 ** 2, x3 ** 2 - x1 ** 2 + y3 ** 2 - y1 ** 2])
    cx, cy = np.linalg.solve(a, b)
    return (float(cx), float(cy))
