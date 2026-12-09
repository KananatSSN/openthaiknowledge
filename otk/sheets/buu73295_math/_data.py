"""Witness functions for ข้อ 12 (digest 12–16): given ∫₁⁸f = F, ∫₁⁸g = G and ∫₄⁸f = H, take f piecewise constant (F − H)/3 on [1, 4]
and H/4 on [4, 8], and g constant G/7 on [1, 8]. Any functions with these integrals give the same answers; the checks integrate
the witnesses by Gauss quadrature, split at 4.
"""

from otk.sheets._shared.calculus import gauss


def witnesses(F, G, H):
    def f(x):
        return (F - H) / 3 if x < 4 else H / 4

    def g(x):
        return G / 7

    return f, g


def integral(h, a, b):
    """∫ₐᵇ h for a piecewise h with a break at 4 (orientation respected)."""
    if a > b:
        return -integral(h, b, a)
    cuts = [a] + [c for c in (4.0,) if a < c < b] + [b]
    return sum(gauss(h, lo, hi) for lo, hi in zip(cuts, cuts[1:]))
