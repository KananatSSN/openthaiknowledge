"""ข้อ 14 — x + y สำหรับ 2⟨x, y, −1⟩ − 3⟨y, 2, x + y⟩ = ⟨0, −y, 1 − 6x⟩: x = 3, y = 2, so 5.

``check`` solves all three components by least squares. The variants keep the third component consistent by
using the scaled problem a⟨…⟩ − b⟨…⟩ only where it stays consistent (b = 3 fixed, a varied; see _eq14).
"""

from ._eq14 import by_hand, by_numpy

PARAMS = {"a": 2.0, "b": 3.0, "scale": 1.0}
ANSWER = 5.0
VARIANTS = [{"b": 3.0, "a": 2.0, "scale": 2.0}, {"scale": -1.0}, {"scale": 0.5}]
TOL = 1e-9


def solve(a=2.0, b=3.0, scale=1.0):
    x, y = by_hand(a, b)
    return scale * (x + y)


def check(a=2.0, b=3.0, scale=1.0):
    x, y = by_numpy(a, b)
    return scale * (x + y)
