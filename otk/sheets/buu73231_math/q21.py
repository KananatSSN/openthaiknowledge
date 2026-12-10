"""ข้อ 21 — (x + 2)/(y + 2) = (y/x)dy/dx, y(3) = −3: separable, x(x + 2)dx = y(y + 2)dy, so x³/3 + x² = y³/3 + y² + C; at (3, −3),
18 = 0 + C: C = 18, y³ + 3y² = x³ + 3x² − 54 (the branch through (3, −3) has y < −2).

The answer is (C, y(2.5), y(2.8)). ``solve`` takes the smallest real root of the cubic in y (numpy); ``check`` integrates
dy/dx = x(x + 2)/(y(y + 2)) backwards from (3, −3) with a hand-written RK4.
"""

import numpy as np

PARAMS = {"y3": -3.0}
XS = (2.5, 2.8)
VARIANTS = [{"y3": -3.5}, {"y3": -4.0}, {"y3": -5.0}]
TOL = 1e-7


def solve(y3=-3.0):
    c = 9 + 9 - (y3 ** 3 / 3 + y3 * y3)
    ys = []
    for x in XS:
        rhs = 3 * (x ** 3 / 3 + x * x - c)
        roots = [r.real for r in np.roots([1.0, 3.0, 0.0, -rhs]) if abs(r.imag) < 1e-9]
        ys.append(float(min(roots)))
    return (c, ys[0], ys[1])


def check(y3=-3.0):
    def f(x, y):
        return x * (x + 2) / (y * (y + 2))

    def run(x_end, n=4000):
        x, y = 3.0, y3
        h = (x_end - 3.0) / n
        for _ in range(n):
            k1 = f(x, y)
            k2 = f(x + h / 2, y + h * k1 / 2)
            k3 = f(x + h / 2, y + h * k2 / 2)
            k4 = f(x + h, y + h * k3)
            y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            x += h
        return y

    y = run(XS[0])
    c = XS[0] ** 3 / 3 + XS[0] ** 2 - (y ** 3 / 3 + y * y)        # the constant read back from the integrated point
    return (c, y, run(XS[1]))


ANSWER = solve()
