"""Ordinary and singular points of P₀(x)y″ + P₁(x)y′ + P₂(x)y = 0 with polynomial-like coefficients.

Each coefficient is (scale, ((root, multiplicity), …), has_sin): scale·Π(x − root)^m, times sin x when has_sin
(None for a zero coefficient). ``classify`` counts orders: the zeros of P₀ are the singular points, and one is regular
when P₁/P₀ has a pole of order ≤ 1 and P₂/P₀ of order ≤ 2 there. ``classify_numeric`` finds the zeros of P₀ with numpy
and tests whether (x − x₀)P₁/P₀ and (x − x₀)²P₂/P₀ stay bounded as x → x₀.
"""

import math

import numpy as np


def _value(coef, x):
    if coef is None:
        return 0.0
    scale, roots, has_sin = coef
    out = scale * (math.sin(x) if has_sin else 1.0)
    for r, m in roots:
        out *= (x - r) ** m
    return out


def _order(coef, r):
    if coef is None:
        return math.inf
    scale, roots, has_sin = coef
    return sum(m for root, m in roots if root == r) + (1 if has_sin and r == 0 else 0)


def classify(p0, p1, p2):
    out = []
    for r in sorted({root for root, _ in p0[1]}):
        k = _order(p0, r)
        regular = k - _order(p1, r) <= 1 and k - _order(p2, r) <= 2
        out.append((float(r), "regular" if regular else "irregular"))
    return tuple(out)


def classify_numeric(p0, p1, p2):
    poly = np.poly([root for root, m in p0[1] for _ in range(m)]) if p0[1] else np.array([1.0])
    zeros = sorted({round(float(z.real), 4) for z in np.roots(poly)}) if len(poly) > 1 else []
    out = []
    for r in zeros:
        def bounded(coef, power):
            a = [abs(e ** power * _value(coef, r + e) / _value(p0, r + e)) for e in (1e-3, 1e-5)]
            return a[1] < 10 * a[0] + 1e-9

        out.append((float(r), "regular" if bounded(p1, 1) and bounded(p2, 2) else "irregular"))
    return tuple(out)
