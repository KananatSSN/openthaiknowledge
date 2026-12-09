"""ข้อ 1.6 — f = xy + y²cos(y/x) is homogeneous of degree 2: f(tx, ty) = t²f(x, y).

The answer is the degree. ``check`` measures ln(f(tx, ty)/f(x, y))/ln t at sample points. The parameter m is the power of the
first term x^{m−1}y (m = 2 as printed) — for m ≠ 2 the function is not homogeneous and the answer is None.
"""

import math

PARAMS = {"m": 2}
ANSWER = 2
VARIANTS = [{"m": 3}, {"m": 1}, {"m": 4}]


def solve(m=2):
    return 2 if m == 2 else None


def check(m=2):
    def f(x, y):
        return x ** (m - 1) * y + y * y * math.cos(y / x)

    degrees = set()
    for x, y in ((1.0, 0.5), (2.0, 1.3), (0.7, 0.2)):
        for t in (2.0, 3.5):
            degrees.add(round(math.log(f(t * x, t * y) / f(x, y)) / math.log(t), 9))
    return round(degrees.pop()) if len(degrees) == 1 else None
