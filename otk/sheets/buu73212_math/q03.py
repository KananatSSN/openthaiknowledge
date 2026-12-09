"""ข้อ 3 — กราฟของ y = x + k|x − a| (k = 2, a = 2): a corner at (a, a) = (2, 2) with slope 1 − k = −1 on the left and 1 + k = 3
on the right; the y-intercept is k a = 4.

The answer is (corner, left slope, right slope, y-intercept) = ((2, 2), −1, 3, 4). ``check`` evaluates and differences.
"""

PARAMS = {"k": 2.0, "a": 2.0}
ANSWER = ((2.0, 2.0), -1.0, 3.0, 4.0)
VARIANTS = [{"k": 0.5}, {"a": -1.0}, {"k": 3.0, "a": 1.0}]
TOL = 1e-8
NOTE = "A sketch; recorded as the key features the item names (intercepts, vertex, corner or jump)."


def solve(k=2.0, a=2.0):
    return ((a, a), 1 - k, 1 + k, k * abs(a))


def check(k=2.0, a=2.0):
    def y(x):
        return x + k * abs(x - a)

    return ((a, y(a)), y(a - 1) - y(a - 2), y(a + 2) - y(a + 1), y(0.0))
