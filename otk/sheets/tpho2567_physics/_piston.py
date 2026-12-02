"""Authoring constants and quadrature for the isothermal piston model."""

KB = 1.38e-23


def integral(f, a, b, n=1000):
    step = (b - a) / n
    return (
        step / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * step) for i in range(1, n)))
    )
