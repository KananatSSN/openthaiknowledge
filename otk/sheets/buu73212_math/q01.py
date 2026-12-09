"""ข้อ 1 — กราฟของ f(x) = m x + b (m = 4, b = 8): a line crossing the x-axis at (−b/m, 0) = (−2, 0) and the y-axis at (0, b) = (0, 8).

The answer is (x-intercept, y-intercept) = (−2, 8). ``check`` finds the root by bisection and evaluates f(0).
"""

PARAMS = {"m": 4.0, "b": 8.0}
ANSWER = (-2.0, 8.0)
VARIANTS = [{"m": -2.0}, {"b": -3.0}, {"m": 0.5, "b": 1.0}]
TOL = 1e-9
NOTE = "A sketch; recorded as the key features the item names (intercepts, vertex, corner or jump)."


def solve(m=4.0, b=8.0):
    return (-b / m, b)


def check(m=4.0, b=8.0):
    def f(x):
        return m * x + b

    lo, hi = -1e3, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return ((lo + hi) / 2, f(0.0))
