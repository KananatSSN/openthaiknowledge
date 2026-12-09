"""Arithmetic in Z[√−d]: a + b√−d as (a, b), norm a² + db², units ±1 (d ≥ 2)."""

from itertools import product


def mul(x, y, d):
    return (x[0] * y[0] - d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def norm(x, d):
    return x[0] ** 2 + d * x[1] ** 2


def divides(y, x, d):
    """Whether y | x in Z[√−d]: x·ȳ/N(y) has whole components."""
    n = norm(y, d)
    a, b = mul(x, (y[0], -y[1]), d)
    return n != 0 and a % n == 0 and b % n == 0


def proper_factor(x, d):
    """A divisor of x of norm strictly between 1 and N(x), by the norm (None if there is none)."""
    N = norm(x, d)
    for m in range(2, N):
        if N % m:
            continue
        for a in range(-int(m ** 0.5) - 1, int(m ** 0.5) + 2):
            for b in range(-int((m / d) ** 0.5) - 1, int((m / d) ** 0.5) + 2):
                if norm((a, b), d) == m and divides((a, b), x, d):
                    return (a, b)
    return None


def box(r):
    return [(a, b) for a, b in product(range(-r, r + 1), repeat=2)]
