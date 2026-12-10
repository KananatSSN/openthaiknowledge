"""ข้อ 1 — Σ(xᵢ − 1)² = Σxᵢ² − 2Σxᵢ + n = 2569 − 4052 + 2569 = 1086.

The answer is the sum. ``check`` builds a concrete sequence (n − 1 equal values and one more) with the two given sums and adds up
directly."""

PARAMS = {'n': 2569, 's': 2026, 'q': 2569}
ANSWER = 1086
VARIANTS = [{'s': 1000}, {'q': 3000}, {'n': 100, 's': 50, 'q': 70}]
TOL = 1e-6


def solve(n=2569, s=2026, q=2569):
    return q - 2 * s + n


def check(n=2569, s=2026, q=2569):
    import math
    m = n - 1
    # m a + b = s, m a^2 + b^2 = q  ->  m(m + 1) a^2 - 2 m s a + s^2 - q = 0
    A, B, C = m * (m + 1), -2 * m * s, s * s - q
    a = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    b = s - m * a
    v = m * (a - 1) ** 2 + (b - 1) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
