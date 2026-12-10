"""ข้อ 23–26 — ทรงตันภายในทรงกระบอก x² + y² = R² (R = 3/2), ใต้ระนาบ x + z = c (c = 16), เหนือ z = 0. ข้อ 23: z สูงสุด.

On the solid, z ≤ c − x and x ≥ −R, so the highest point has z = c + R = 35/2.
``check`` samples the top surface over the disc.
"""

import math

PARAMS = {"R": 1.5, "c": 16.0}
ANSWER = 17.5
VARIANTS = [{"R": 2.0}, {"c": 10.0}, {"R": 1.0, "c": 5.0}]
TOL = 1e-9


def solve(R=1.5, c=16.0):
    return c + R


def check(R=1.5, c=16.0):
    return max(c - R * math.cos(2 * math.pi * k / 7200) for k in range(7200))
