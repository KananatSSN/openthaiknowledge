"""ข้อ 1 — f(x) = (9/4)x^{4/3} − a x^{1/3} (a = 18): f′ = 3x^{1/3} − (a/3)x^{−2/3} = 3x^{−2/3}(x − a/9): critical x = 0 (f′ undefined) and
x = a/9 = 2. f′ < 0 on both sides of 0 and > 0 after 2, so x = 0 is not an extremum; ค่าต่ำสุดสัมพัทธ์ f(2) = −(27/2)∛2; ไม่มีค่าสูงสุด.

The answer is (critical points, relative maxima, (min, at)). ``check`` scans f on a grid for local extrema (real cube roots)
and refines by golden-section search; the critical point at 0 is found where the slope blows up.
"""

import math

PARAMS = {"a": 18.0}
ANSWER = ((0.0, 2.0), (), (-13.5 * 2 ** (1 / 3), 2.0))
VARIANTS = [{"a": 9.0}, {"a": 36.0}, {"a": 4.5}]
TOL = 1e-6


def _cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)


def _f(a, x):
    return 2.25 * _cbrt(x) ** 4 - a * _cbrt(x)


def solve(a=18.0):
    x1 = a / 9
    return ((0.0, x1), (), (_f(a, x1), x1))


def check(a=18.0):
    xs = [-10 + i * 0.001 for i in range(20001)]
    extrema = []
    for i in range(1, len(xs) - 1):
        y0, y1, y2 = _f(a, xs[i - 1]), _f(a, xs[i]), _f(a, xs[i + 1])
        if (y1 > y0 and y1 > y2) or (y1 < y0 and y1 < y2):
            sign = 1 if y1 > y0 else -1
            lo, hi = xs[i - 1], xs[i + 1]
            g = (math.sqrt(5) - 1) / 2
            for _ in range(100):
                m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
                lo, hi = (lo, m2) if sign * _f(a, m1) > sign * _f(a, m2) else (m1, hi)
            x = round((lo + hi) / 2, 5) + 0.0
            extrema.append((sign, _f(a, x), x))
    h = 1e-9
    steep = abs(_f(a, h) - _f(a, -h)) / (2 * h) > 1e3         # the slope blows up at 0
    crit = tuple(sorted({x for _, _, x in extrema} | ({0.0} if steep else set())))
    maxima = tuple((v, x) for s, v, x in extrema if s > 0)
    minimum = next((v, x) for s, v, x in extrema if s < 0)
    return (crit, maxima, minimum)
