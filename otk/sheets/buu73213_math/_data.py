"""ข้อ 18–21: ∫₁⁹f = F, ∫₄⁹f = G, ∫₉¹g = H (F = 6, G = 11, H = 3).

``witness`` builds concrete functions with these integrals — f = α on [1, 4), β on [4, 9]; g = γ on [1, 9] — so the check
integrates real functions by Gauss quadrature instead of applying the integral rules.
"""

from otk.sheets._shared.calculus import gauss


def witness(F, G, H):
    beta = G / 5
    alpha = (F - G) / 3
    gamma = -H / 8

    def f(x):
        return alpha if x < 4 else beta

    def g(x):
        return gamma

    return f, g


def integral(h, a, b):
    """Gauss quadrature split at the break x = 4, signed for b < a."""
    if a == b:
        return 0.0
    if a > b:
        return -integral(h, b, a)
    pieces = [(a, min(b, 4.0)), (max(a, 4.0), b)]
    return sum(gauss(h, lo, hi) for lo, hi in pieces if hi > lo)
