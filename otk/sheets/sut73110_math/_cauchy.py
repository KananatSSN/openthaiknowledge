"""Variation of parameters for x²y″ + xy′ − y = k x^p (y₁ = x, y₂ = 1/x), numerically (checks only)."""

from otk.sheets._shared.calculus import gauss


def wronskian(x, h=1e-5):
    return x * (-1 / x ** 2) - (1 / x) * ((x + h) - (x - h)) / (2 * h)


def u_of(x, k, p):
    """u(x) − u(1) with u′ = −y₂ g / W, g = k x^{p−2}."""
    return gauss(lambda t: -(1 / t) * k * t ** (p - 2) / wronskian(t), 1.0, x)


def v_of(x, k, p):
    """v(x) − v(1) with v′ = y₁ g / W."""
    return gauss(lambda t: t * k * t ** (p - 2) / wronskian(t), 1.0, x)
