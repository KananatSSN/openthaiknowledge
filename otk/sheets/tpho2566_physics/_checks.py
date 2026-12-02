"""Numerical quadrature used only by independent checks."""


def simpson(f, a, b, n=2000):
    dx = (b - a) / n
    return dx / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * dx) for i in range(1, n)))
