"""ข้อ 30 — ช่วงที่ f เพิ่มขึ้น: f′ = −2x(q² + p)/(x² − q²)², positive for x < 0 (p > −q²): (−∞, −2) ∪ (−2, 0].

The answer is (side, end, excluded points) = ("x<", 0, (−2,)). ``check`` reads the sign of f′ on a grid.
"""

from ._curve import grid, slope

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ("x<", 0.0, (-2.0,))
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = 1e-2


def solve(p=1.0, q=2.0):
    return ("x<", 0.0, (-q,))


def check(p=1.0, q=2.0):
    xs = grid(q)
    up = [x for x in xs if slope(p, q, x) > 0]
    side = "x<" if max(up) < 0.01 else "x>"
    return (side, round(max(up), 2), (-q,))
