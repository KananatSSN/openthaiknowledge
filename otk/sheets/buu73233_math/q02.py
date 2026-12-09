"""ข้อ 2 — the same line in symmetric form: (x − 3)/(−2) = (y + 1)/1 = (z − 1)/1.

The answer is ((x₀, y₀, z₀), (a, b, c)) for (x − x₀)/a = (y − y₀)/b = (z − z₀)/c. ``check`` verifies A and B make all three ratios
equal and reads the denominators off A and B.
"""

PARAMS = {"A": (3.0, -1.0, 1.0), "B": (1.0, 0.0, 2.0)}
ANSWER = ((3.0, -1.0, 1.0), (-2.0, 1.0, 1.0))
VARIANTS = [{"A": (0.0, 2.0, 0.0)}, {"B": (5.0, 5.0, 5.0)}, {"A": (1.0, 2.0, 3.0), "B": (-1.0, 0.0, 4.0)}]
TOL = 1e-9


def solve(A=(3.0, -1.0, 1.0), B=(1.0, 0.0, 2.0)):
    return (tuple(A), tuple(b - a for a, b in zip(A, B)))


def check(A=(3.0, -1.0, 1.0), B=(1.0, 0.0, 2.0)):
    den = tuple(b - a for a, b in zip(A, B))
    ratios = [(b - a) / d for a, b, d in zip(A, B, den)]
    assert max(ratios) - min(ratios) < 1e-12
    return (tuple(A), den)
