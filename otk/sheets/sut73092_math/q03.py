"""ข้อ 3–6 — f(x, y) = x³ + y³ − 3a xy (a = 1). ข้อ 3: จำนวนจุดวิกฤต.

x² = a y and y² = a x give (0, 0) and (a, a): two points for a ≠ 0 (one for a = 0).
``check`` runs Newton's method from a grid and counts distinct limits.
"""

from ._crit import critical_points

PARAMS = {"a": 1.0}
ANSWER = 2
VARIANTS = [{"a": 2.0}, {"a": -1.0}, {"a": 0.5}]


def solve(a=1.0):
    return 1 if a == 0 else 2


def check(a=1.0):
    return len(critical_points(lambda x, y: x ** 3 + y ** 3 - 3 * a * x * y))
