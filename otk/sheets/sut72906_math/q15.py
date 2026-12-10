"""ข้อ 15 — x − y สำหรับ ⟨x, −z, x⟩ + ⟨z, x, z⟩ = y⟨2, 1, −1⟩ + ⟨5, 0, 8⟩: (x, y, z) = (4, 1, 3), so 3.

``check`` solves the 3×3 system with numpy.
"""

from ._eq15 import by_hand, by_numpy

PARAMS = {"a": 5.0, "b": 0.0, "c": 8.0}
ANSWER = 3.0
VARIANTS = [{"a": 2.0}, {"b": 3.0}, {"c": 11.0, "a": -1.0}]
TOL = 1e-9


def solve(a=5.0, b=0.0, c=8.0):
    x, y, z = by_hand(a, b, c)
    return x - y


def check(a=5.0, b=0.0, c=8.0):
    x, y, z = by_numpy(a, b, c)
    return x - y
