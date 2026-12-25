"""ข้อ 11 — p²/q = (z₁ + z₂)²/(z₁z₂) = z₁z̄₂ + z̄₁z₂ + 2, so the real part is p²/(2q) − 1: choice 4.

``forms`` holds (m, k, n) for each choice pᵐ/(k·qⁿ) − 1. The answer lists the right ones. ``check`` uses numbers of size 1."""
import cmath

PARAMS = {'forms': ((1, 2, 2), (2, 2, 2), (1, 1, 2), (2, 2, 1))}
ANSWER = (4,)
VARIANTS = [{'forms': ((2, 2, 1), (2, 1, 1), (1, 2, 1), (2, 4, 1))}, {'forms': ((1, 1, 1), (2, 2, 1), (2, 2, 1), (3, 2, 1))},
            {'forms': ((1, 2, 2), (2, 2, 2), (1, 1, 2), (2, 1, 1))}]


def solve(forms):
    return tuple(i for i, f in enumerate(forms, 1) if f == (2, 2, 1))


def check(forms):
    good = [True] * len(forms)
    for s, t in ((0.3, 1.9), (2.2, -1.1), (3.0, 0.4)):
        z, w = cmath.exp(1j * s), cmath.exp(1j * t)
        p, q = -(z + w), z * w
        for i, (m, k, n) in enumerate(forms):
            good[i] &= abs(p ** m / (k * q ** n) - 1 - (z * w.conjugate()).real) < 1e-9
    return tuple(i for i, g in enumerate(good, 1) if g)
