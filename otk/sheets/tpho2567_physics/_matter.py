"""Constants supplied in TPhO 2567 theory problem 3 (SI), and a shared minimiser."""

from math import pi, sqrt

ME = 9.11e-31
MP = 1.67e-27
E = 1.60e-19
EPS0 = 8.85e-12
G = 6.67e-11
H = 6.63e-34
EV = 1.602e-19
RY_EV = 13.6
A0 = 0.529e-10
ANG = 1e-10


def kinetic(eta, radius):
    """Confined kinetic energy h^2/(2 m (eta r)^2) in joules."""
    return H**2 / (2 * ME * (eta * radius) ** 2)


def minimise(f, lo, hi, steps=200):
    """Golden-section minimum of a unimodal f on [lo, hi]; returns (x, f(x))."""
    ratio = (sqrt(5) - 1) / 2
    a, b = lo, hi
    for _ in range(steps):
        c, d = b - ratio * (b - a), a + ratio * (b - a)
        if f(c) < f(d):
            b = d
        else:
            a = c
    x = (a + b) / 2
    return x, f(x)


def coulomb_work(charge_product, radius, n=4000):
    """Work to separate charges from radius to infinity, by quadrature in t=ln(r'/r)."""
    from ._piston import integral
    from math import exp

    return integral(
        lambda t: charge_product / (4 * pi * EPS0 * radius * exp(t)), 0, 40, n=n
    )
