"""ข้อ 7 — f(x) = x^{5/3} − a x^{2/3} (a = 5): f′ = (5/3)x^{−1/3}(x − 2a/5): critical x = 0 (f′ undefined) and x = 2a/5 = 2;
f′ > 0 for x < 0, < 0 on (0, 2), > 0 after: ค่าสูงสุดสัมพัทธ์ 0 ที่ x = 0, ค่าต่ำสุดสัมพัทธ์ f(2) = −3∛4 ที่ x = 2.

The answer is (critical points, (max, at), (min, at)). ``check`` scans f on a grid for local extrema and refines by
golden-section search (real cube roots throughout).
"""

import math

PARAMS = {"a": 5.0}
ANSWER = ((0.0, 2.0), (0.0, 0.0), (-3 * 4 ** (1 / 3), 2.0))
VARIANTS = [{"a": 10.0}, {"a": 2.5}, {"a": 1.0}]
TOL = 1e-6


def _cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)


def _f(a, x):
    return _cbrt(x) ** 5 - a * _cbrt(x) ** 2


def solve(a=5.0):
    x1 = 2 * a / 5
    return ((0.0, x1), (0.0, 0.0), (_f(a, x1), x1))


def check(a=5.0):
    xs = [-5 + i * 0.001 for i in range(20001)]
    found = []
    for i in range(1, len(xs) - 1):
        y0, y1, y2 = _f(a, xs[i - 1]), _f(a, xs[i]), _f(a, xs[i + 1])
        if (y1 >= y0 and y1 >= y2) or (y1 <= y0 and y1 <= y2):
            sign = 1 if y1 >= y0 else -1
            lo, hi = xs[i - 1], xs[i + 1]
            g = (math.sqrt(5) - 1) / 2
            for _ in range(100):
                m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
                lo, hi = (lo, m2) if sign * _f(a, m1) > sign * _f(a, m2) else (m1, hi)
            x = round((lo + hi) / 2, 5) + 0.0
            found.append((x, _f(a, x), sign))
    mx = next((v, x) for x, v, s in found if s > 0)
    mn = next((v, x) for x, v, s in found if s < 0)
    return (tuple(sorted({x for x, _, _ in found})), mx, mn)
