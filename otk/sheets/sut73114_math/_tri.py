"""The triangle of ข้อ 1–5: y ≤ x, x + y ≥ c, x ≤ c, sampled by its half-planes (checks only)."""


def inside(c, x, y):
    return y <= x + 1e-12 and x + y >= c - 1e-12 and x <= c + 1e-12


def column(c, x, n=20000):
    """(lowest, highest) y in the triangle at abscissa x, by scanning."""
    ys = [-c + 3 * c * k / n for k in range(n + 1)]
    inner = [y for y in ys if inside(c, x, y)]
    return min(inner), max(inner)


def row(c, y, n=20000):
    xs = [-c + 3 * c * k / n for k in range(n + 1)]
    inner = [x for x in xs if inside(c, x, y)]
    return min(inner), max(inner)
