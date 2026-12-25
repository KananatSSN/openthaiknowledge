"""ข้อ 21 — u⃗ × v⃗ = (−2, 6, 5); only i⃗ + j⃗ − k⃗ has a nonzero dot product with it (−1), so choice 4.

The answer lists the vectors not perpendicular to u⃗ × v⃗. ``check`` asks instead which vectors are not combinations
su⃗ + tv⃗."""
from fractions import Fraction

PARAMS = {'u': (2, -1, 2), 'v': (1, 2, -2), 'options': ((3, 1, 0), (1, -3, 4), (4, 3, -2), (1, 1, -1), (0, -5, 6))}
ANSWER = (4,)
VARIANTS = [{'u': (1, 2, 0)}, {'v': (0, -5, 6)}, {'u': (1, 0, 0), 'v': (0, 1, 0)}]


def solve(u, v, options):
    w = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return tuple(i for i, p in enumerate(options, 1) if sum(a * b for a, b in zip(w, p)) != 0)


def check(u, v, options):
    out = []
    for n, p in enumerate(options, 1):
        i, j = next((i, j) for i, j in ((0, 1), (0, 2), (1, 2)) if u[i] * v[j] != u[j] * v[i])
        d = u[i] * v[j] - u[j] * v[i]
        s, t = Fraction(p[i] * v[j] - p[j] * v[i], d), Fraction(u[i] * p[j] - u[j] * p[i], d)
        if any(s * a + t * b != c for a, b, c in zip(u, v, p)):
            out.append(n)
    return tuple(out)
