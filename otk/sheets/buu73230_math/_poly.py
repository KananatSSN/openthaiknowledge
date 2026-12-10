"""Critical points, monotonicity, extrema, concavity and inflection points of a polynomial (coefficients highest first).

``analysis`` takes the real roots of f′ and f″ from numpy's companion-matrix roots (rounded, clustered) and reads signs at
interval midpoints; adjacent intervals with the same sign merge. ``analysis_numeric`` uses only values of f: it finds
where a finite-difference derivative changes sign or touches zero (a local minimum of its absolute value below 10⁻⁷,
refined by golden-section search), so a double root such as x = 0 of f′ = 4x²(x − 3) is still found.
"""

import math

import numpy as np


def _f(c, x):
    return float(np.polyval(c, x))


def _merge(points, sign):
    """Split the line at ``points``, label each piece by ``sign``, merge neighbours with the same label."""
    ends = ["-inf"] + list(points) + ["inf"]
    runs = []
    for a, b in zip(ends, ends[1:]):
        s = sign(a, b)
        if runs and runs[-1][0] == s:
            runs[-1] = (s, runs[-1][1], b)
        else:
            runs.append((s, a, b))
    return (tuple((a, b) for s, a, b in runs if s > 0), tuple((a, b) for s, a, b in runs if s < 0))


def _report(c, crit, d1sign, infl_cands, d2sign):
    inc, dec = _merge(crit, d1sign)
    ends = ["-inf"] + list(crit) + ["inf"]
    maxima, minima = [], []
    for k, x in enumerate(crit):
        a, b = d1sign(ends[k], x), d1sign(x, ends[k + 2])
        if a > 0 > b:
            maxima.append((_f(c, x), x))
        elif a < 0 < b:
            minima.append((_f(c, x), x))
    up, down = _merge(infl_cands, d2sign)
    e2 = ["-inf"] + list(infl_cands) + ["inf"]
    infl = tuple((x, _f(c, x)) for k, x in enumerate(infl_cands) if d2sign(e2[k], x) != d2sign(x, e2[k + 2]))
    return tuple(crit), inc, dec, tuple(maxima), tuple(minima), up, down, infl


def _sign_at(poly, points):
    def sign(a, b):
        lo = (points[0] - 1 if points else -1.0) if a == "-inf" else a
        hi = (points[-1] + 1 if points else 1.0) if b == "inf" else b
        return 1 if _f(poly, (lo + hi) / 2) > 0 else -1
    return sign


def _real_roots(poly):
    if len(poly) < 2:
        return []
    out = sorted({round(float(r.real), 6) + 0.0 for r in np.roots(poly) if abs(r.imag) < 1e-6})
    return out


def analysis(c):
    d1, d2 = np.polyder(c), np.polyder(c, 2)
    crit, infl = _real_roots(d1), _real_roots(d2)
    return _report(c, crit, _sign_at(d1, crit), infl, _sign_at(d2, infl))


def _zeros(g, lo=-20.0, hi=20.0, n=8001):
    xs = [lo + (hi - lo) * i / (n - 1) + 1.234e-4 for i in range(n)]
    vals = [g(x) for x in xs]
    out = []
    for i in range(1, n - 1):
        a, b = xs[i - 1], xs[i]
        if vals[i - 1] * vals[i] < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(a) * g(m) > 0 else (a, m)
            out.append(round((a + b) / 2, 6) + 0.0)
        elif abs(vals[i]) < abs(vals[i - 1]) and abs(vals[i]) < abs(vals[i + 1]) and vals[i - 1] * vals[i + 1] > 0:
            a, b = xs[i - 1], xs[i + 1]
            gr = (math.sqrt(5) - 1) / 2
            for _ in range(100):
                m1, m2 = b - gr * (b - a), a + gr * (b - a)
                a, b = (a, m2) if abs(g(m1)) < abs(g(m2)) else (m1, b)
            if abs(g((a + b) / 2)) < 1e-7:
                out.append(round((a + b) / 2, 6) + 0.0)
    return sorted(set(out))


def analysis_numeric(c):
    def d1(x, h=1e-4):
        return (_f(c, x + h) - _f(c, x - h)) / (2 * h)

    def d2(x, h=1e-3):
        return (_f(c, x + h) - 2 * _f(c, x) + _f(c, x - h)) / (h * h)

    crit, infl = _zeros(d1), _zeros(d2)

    def numsign(g, pts):
        def sign(a, b):
            lo = (pts[0] - 1 if pts else -1.0) if a == "-inf" else a
            hi = (pts[-1] + 1 if pts else 1.0) if b == "inf" else b
            return 1 if g((lo + hi) / 2) > 0 else -1
        return sign

    return _report(c, crit, numsign(d1, crit), infl, numsign(d2, infl))
