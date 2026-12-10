"""Numeric Laplace transforms for the checks of the Laplace items.

``transform`` integrates f(t)e^{−st} by Gauss pieces cut at f's break points (shared ``laplace``); ``talbot`` inverts
F(s) by the fixed Talbot contour (Abate–Valkó, M = 24: about 1e−12 in double precision); ``invert`` inverts a sum of
delayed terms e^{−cs}F_k(s), one Talbot inversion per term shifted by c, and reports the delta part lim_{s→∞} F_k(s).
"""

import cmath
import math

from otk.sheets._shared.calculus import laplace


def transform(f, s, breaks=()):
    cut = sorted({*breaks, 2.0, 8.0, 16.0, 40.0})
    return laplace(f, s, tuple(cut))


def talbot(big_f, t, m=24, sigma=0.0):
    """f(t) for F(s); a shift sigma beyond the rightmost pole inverts F(s + sigma) and multiplies by e^{sigma t}."""
    if sigma:
        return math.exp(sigma * t) * talbot(lambda s: big_f(s + sigma), t, m)
    r = 2 * m / (5 * t)
    total = 0.5 * (big_f(complex(r)) * cmath.exp(r * t)).real
    for k in range(1, m):
        th = k * math.pi / m
        cot = math.cos(th) / math.sin(th)
        d = r * th * complex(cot, 1)
        total += (cmath.exp(t * d) * big_f(d) * complex(1, th + (th * cot - 1) * cot)).real
    return r / m * total


def invert(terms, ts, sigma=0.0):
    """terms: (F_k, c_k) for e^{−c_k s}F_k(s). Returns (f at each t, ((c_k, delta weight), …) for nonzero weights)."""
    deltas, regular = [], []
    for big_f, c in terms:
        weight = big_f(1e9).real
        weight = weight if abs(weight) > 1e-6 else 0.0
        if weight:
            deltas.append((c, weight))
        regular.append((lambda s, big_f=big_f, w=weight: big_f(s) - w, c))
    values = tuple(sum(talbot(g, t - c, sigma=sigma) for g, c in regular if t > c) for t in ts)
    return values, tuple(deltas)
