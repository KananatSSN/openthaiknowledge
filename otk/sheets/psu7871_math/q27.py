"""ข้อ 27 — ∛(n⁶ + 5n⁴ + …) ≈ n² + 5/3 and ∛(n⁶ − 4n⁴ − …) ≈ n² − 4/3, so the difference tends to 3.

The answer is the limit. ``p``, ``q`` are the coefficients (n⁴, n², 1) under each root. ``solve`` uses the expansion; ``check`` evaluates
at large n with a − b = (A − B)/(a² + ab + b²)."""

PARAMS = {'p': (5, 4, 3), 'q': (-4, -3, -2)}
ANSWER = 3.0
VARIANTS = [{'p': (8, 0, 0)}, {'q': (1, 0, 0)}, {'p': (2, 1, 1), 'q': (-7, 0, 5)}]
TOL = 1e-6


def solve(p=(5, 4, 3), q=(-4, -3, -2)):
    return (p[0] - q[0]) / 3


def check(p=(5, 4, 3), q=(-4, -3, -2)):
    n = 10.0 ** 5
    A = n ** 6 + p[0] * n ** 4 + p[1] * n ** 2 + p[2]
    B = n ** 6 + q[0] * n ** 4 + q[1] * n ** 2 + q[2]
    a, b = A ** (1 / 3), B ** (1 / 3)
    diff = ((p[0] - q[0]) * n ** 4 + (p[1] - q[1]) * n ** 2 + (p[2] - q[2])) / (a * a + a * b + b * b)
    return round(diff, 6)
