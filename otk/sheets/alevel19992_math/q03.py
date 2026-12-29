"""ข้อ 3 — ก holds because a³ ≤ a for a ≤ −1; in ข the left side is negative; in ค a = −b gives a⁴ = b⁴.

``m`` and ``n`` are the powers of the cube roots in ข. The answer lists the correct statements.
``check`` tries numbers."""

PARAMS = {'m': 2, 'n': 1}
ANSWER = 'ก'
VARIANTS = [{'n': 2}, {'m': 1}, {'m': 1, 'n': 4}]


def solve(m=2, n=1):
    return 'ก, ข' if (m + n) % 2 == 0 else 'ก'


def check(m=2, n=1):
    def cbrt(x):
        return x ** (1 / 3) if x >= 0 else -(-x) ** (1 / 3)
    first = all(a <= cbrt(a) + 1e-9 for a in range(-200, 0))
    second = all(abs(cbrt(-a) ** m * cbrt(-b) ** n - cbrt(a) ** m * cbrt(b) ** n) < 1e-9
                 for a in range(1, 12) for b in range(1, 12))
    third = all((-(c ** 0.5)) ** 4 < (c ** 0.5) ** 4 for c in range(1, 50))
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t)
