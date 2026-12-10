"""ข้อ 16–17 — ทรงตันในอัฐภาคที่หนึ่งใต้ z = c − y² ระหว่าง x = 0 และ x = a (c = 9, a = 4).

Its shadow is 0 ≤ x ≤ a, 0 ≤ y ≤ √c: area a√c = 12. ``check`` scans y for c − y² ≥ 0.
"""

import math

PARAMS = {"a": 4.0, "c": 9.0}
ANSWER = 12.0
VARIANTS = [{"a": 2.0}, {"c": 4.0}, {"a": 1.0, "c": 16.0}]
TOL = 1e-4


def solve(a=4.0, c=9.0):
    return a * math.sqrt(c)


def check(a=4.0, c=9.0):
    n = 200000
    ys = [2 * math.sqrt(c) * k / n for k in range(n + 1)]
    return round(a * max(y for y in ys if c - y * y >= 0), 4)
