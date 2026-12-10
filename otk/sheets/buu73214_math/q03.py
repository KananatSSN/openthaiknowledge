"""ข้อ 3 — ค่าสูงสุด/ต่ำสุดสัมพัทธ์ของ f = 3x⁴ − 8x³ + 6: f′ changes sign only at x = 2 (− to +), so a ค่าต่ำสุดสัมพัทธ์
f(2) = −10; x = 0 is not an extremum. ไม่มีค่าสูงสุดสัมพัทธ์.

The answer is ((kind, x, f(x)), …) = (("min", 2, −10),). ``solve`` uses the sign rule of ข้อ 2; ``check`` compares f at
x ± 0.01 around numpy's critical points.
"""

from ._poly import critical, critical_numeric, f

PARAMS = {"a": 3.0, "b": -8.0, "c": 6.0}
ANSWER = (("min", 2.0, -10.0),)
VARIANTS = [{"c": 0.0}, {"a": 1.0, "b": -2.0}, {"a": -2.0, "b": 6.0}]
TOL = 1e-6


def solve(a=3.0, b=-8.0, c=6.0):
    out = []
    for x in critical(a, b):
        if x == 0.0:
            continue  # f′ = x²(4ax + 3b) keeps its sign through 0
        out.append(("min" if a > 0 else "max", x, f(a, b, c, x)))
    return tuple(out)


def check(a=3.0, b=-8.0, c=6.0):
    out = []
    for x in critical_numeric(a, b, c):
        left, mid, right = f(a, b, c, x - 0.01), f(a, b, c, x), f(a, b, c, x + 0.01)
        if mid < left and mid < right:
            out.append(("min", x, mid))
        elif mid > left and mid > right:
            out.append(("max", x, mid))
    return tuple(out)
