"""y₁ = xᵃ, y₂ = xᵇ (a = 1, b = −3) of ข้อ 7–10, solutions of y″ + ((1 − a − b)/x)y′ + (ab/x²)y = 0 (= y″ + (3/x)y′ − (3/x²)y)."""


def coefficients(a, b):
    return (1 - a - b, a * b)


def wronskian_numeric(a, b, x, h=1e-6):
    def d(f):
        return (f(x + h) - f(x - h)) / (2 * h)

    return x ** a * d(lambda t: t ** b) - d(lambda t: t ** a) * x ** b
