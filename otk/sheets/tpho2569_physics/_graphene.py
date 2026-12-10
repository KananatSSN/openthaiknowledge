"""Constants and numerics for TPhO 2569 theory problem 2 (electron flow in graphene)."""

E = 1.602e-19
ME = 9.109e-31
M = 0.01 * ME  # effective mass in graphene, as supplied

# Momentum-density profile descriptions offered for parts b and e.
PROFILES = (
    "uniform_against_field",
    "uniform_along_field",
    "parabolic_against_field",
    "parabolic_along_field",
)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(a + i * h)
    return total * h / 3


def bisect(f, lo, hi, steps=200):
    flo = f(lo)
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def dirichlet(rhs, width, n=2000):
    """Solve u'' = rhs(y) on [-w/2, w/2] with u = 0 at both edges.

    Second differences on n intervals, tridiagonal (Thomas) elimination.
    Returns the grid and u on it.
    """
    h = width / n
    ys = [-width / 2 + i * h for i in range(n + 1)]
    # Interior unknowns 1..n-1: u[i-1] - 2u[i] + u[i+1] = h^2 rhs.
    size = n - 1
    diag = [-2.0] * size
    d = [h * h * rhs(ys[i + 1]) for i in range(size)]
    for i in range(1, size):
        factor = 1.0 / diag[i - 1]
        diag[i] -= factor
        d[i] -= factor * d[i - 1]
    u = [0.0] * size
    u[-1] = d[-1] / diag[-1]
    for i in range(size - 2, -1, -1):
        u[i] = (d[i] - u[i + 1]) / diag[i]
    return ys, [0.0, *u, 0.0]


def trapezoid_mean(ys, values):
    total = sum((values[i] + values[i + 1]) * (ys[i + 1] - ys[i]) / 2 for i in range(len(ys) - 1))
    return total / (ys[-1] - ys[0])


def classify(ys, momentum, field_sign=1):
    """Describe a momentum-density profile as one of PROFILES."""
    middle = momentum[len(momentum) // 2]
    against = (middle > 0) != (field_sign > 0)
    spread = max(momentum) - min(momentum)
    uniform = spread <= 1e-9 * abs(middle)
    shape = "uniform" if uniform else "parabolic"
    return PROFILES.index(f"{shape}_{'against' if against else 'along'}_field")
