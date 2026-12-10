"""ข้อ 5–6 — ค่าสูงสุด/ต่ำสุดสัมพัทธ์ของ x³ + y³ − 3a xy (a = 1).

At (0, 0), D = −9a² < 0: a saddle. At (a, a), D = 27a² > 0 with f_xx = 6a: a minimum for a > 0
(value −a³), a maximum for a < 0. So for a = 1 there is no relative maximum (ข้อ 5: "ไม่มีคำตอบที่ถูกต้อง")
and the relative minimum is −1 (ข้อ 6). The answer is (maximum values, minimum values) = ((), (−1,)).
``check`` finds the critical points numerically and classifies them by a finite-difference Hessian.
"""

from ._crit import critical_points, hessian

PARAMS = {"a": 1.0}
ANSWER = ((), (-1.0,))
VARIANTS = [{"a": 2.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=1.0):
    value = -a ** 3
    return ((), (value,)) if a > 0 else ((value,), ())


def check(a=1.0):
    def f(x, y):
        return x ** 3 + y ** 3 - 3 * a * x * y

    maxima, minima = [], []
    for x, y in critical_points(f):
        fxx, fyy, fxy = hessian(f, x, y)
        if fxx * fyy - fxy ** 2 > 1e-6:
            (minima if fxx > 0 else maxima).append(float(f(x, y)))
    return (tuple(maxima), tuple(minima))
