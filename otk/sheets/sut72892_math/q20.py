"""ข้อ 20 — g = qx − p = 2x − 1 (the right piece, where |p − qx| equals it). The answer is (constant, x-coefficient) = (-1.0, 2.0).

``check`` evaluates |p − qx| at two points on the right of c and fits a line.
"""

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = (-1.0, 2.0)
VARIANTS = [{"p": 2.0}, {"q": 4.0}, {"p": -1.0, "q": 3.0}]
TOL = 1e-9


def solve(p=1.0, q=2.0):
    return (-p, q)


def check(p=1.0, q=2.0):
    c = p / q
    x1, x2 = (c - 1.0, c - 2.0) if "x > c" == "x < c" else (c + 1.0, c + 2.0)
    y1, y2 = abs(p - q * x1), abs(p - q * x2)
    slope = (y2 - y1) / (x2 - x1)
    return (y1 - slope * x1, slope)
