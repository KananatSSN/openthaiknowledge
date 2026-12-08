"""f(x) = (x² + p)/(x² − q²) of ข้อ 28–35, sampled numerically (checks only)."""


def f(p, q, x):
    return (x * x + p) / (x * x - q * q)


def slope(p, q, x, h=1e-6):
    return (f(p, q, x + h) - f(p, q, x - h)) / (2 * h)


def curvature_sign(p, q, x, h=1e-4):
    return f(p, q, x + h) - 2 * f(p, q, x) + f(p, q, x - h)


def grid(q, n=4000, span=4.0):
    """Sample points avoiding x = ±q."""
    xs = [-span * q + 2 * span * q * k / n for k in range(n + 1)]
    return [x for x in xs if abs(abs(x) - q) > 1e-3]
