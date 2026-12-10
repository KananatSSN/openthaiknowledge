"""Critical points, monotonicity and relative extrema of a polynomial of degree ≤ 3, f = c₃x³ + c₂x² + c₁x + c₀.

``analysis`` solves f′ = 0 by the quadratic formula and reads each interval's sign off f′ at its midpoint;
``analysis_numeric`` scans a numeric derivative of f on a fine grid, bisects its sign changes, and compares neighbouring
values of f. Intervals use "-inf"/"inf" for unbounded ends; an extremum is (value, at).
"""

import math


def _f(c, x):
    return ((c[0] * x + c[1]) * x + c[2]) * x + c[3]


def _fp(c, x):
    return (3 * c[0] * x + 2 * c[1]) * x + c[2]


def _pack(c, crit, sign):
    ends = ["-inf"] + list(crit) + ["inf"]
    inc, dec = [], []
    for a, b in zip(ends, ends[1:]):
        (inc if sign(a, b) > 0 else dec).append((a, b))
    maxima, minima = [], []
    for k, x in enumerate(crit):
        left, right = sign(ends[k], x), sign(x, ends[k + 2])
        if left > 0 > right:
            maxima.append((_f(c, x), x))
        elif left < 0 < right:
            minima.append((_f(c, x), x))
    return tuple(crit), tuple(inc), tuple(dec), tuple(maxima), tuple(minima)


def analysis(c):
    a, b, k = 3 * c[0], 2 * c[1], c[2]
    if a == 0:
        crit = [] if b == 0 else [-k / b]
    else:
        disc = b * b - 4 * a * k
        crit = [] if disc <= 0 else sorted({(-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)})

    def sign(lo, hi):
        lo = crit[0] - 1 if lo == "-inf" else lo if crit else -1.0
        hi = (crit[-1] + 1 if crit else 1.0) if hi == "inf" else hi
        return 1 if _fp(c, (lo + hi) / 2) > 0 else -1

    return _pack(c, crit, sign)


def analysis_numeric(c, lo=-50.0, hi=50.0, n=20003):
    def d(x, h=1e-5):
        return (_f(c, x + h) - _f(c, x - h)) / (2 * h)

    xs = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    crit = []
    for a, b in zip(xs, xs[1:]):
        if d(a) * d(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if d(a) * d(m) > 0 else (a, m)
            crit.append(round((a + b) / 2, 9))

    def sign(a, b):
        a = lo if a == "-inf" else a
        b = hi if b == "inf" else b
        return 1 if _f(c, b) > _f(c, a) else -1

    return _pack(c, crit, sign)
