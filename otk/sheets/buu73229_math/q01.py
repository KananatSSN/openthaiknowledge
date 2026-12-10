"""ข้อ 1 — f = |x − a| (x ≥ 0), x² (x < 0) (a = 1): the parabola piece never meets the x-axis for x < 0, the V touches it at (a, 0);
f(0) = a: จุดตัดแกน x (1, 0), จุดตัดแกน y (0, 1).

The answer is (x-intercepts, y-intercept). ``check`` scans for zeros of f and evaluates f(0).
"""

PARAMS = {"a": 1.0}
ANSWER = ((1.0,), 1.0)
VARIANTS = [{"a": 3.0}, {"a": 0.5}, {"a": 2.0}]
TOL = 1e-7
NOTE = "A sketch; recorded as the key features that fix it."


def solve(a=1.0):
    return ((a,), a)


def check(a=1.0):
    def f(x):
        return abs(x - a) if x >= 0 else x * x

    xs = [-5 + i * 1e-4 for i in range(100001)]
    zeros = []
    for x in xs:
        if x != 0 and f(x) < 1e-12 and (not zeros or abs(x - zeros[-1]) > 1e-3):
            zeros.append(round(x, 6))
    return (tuple(zeros), f(0.0))
