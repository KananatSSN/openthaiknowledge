"""ข้อ 2.7 — m + n = 6 and mn = 1, so m² + n² = 36 − 2 = 34.

The answer is m² + n² for x² − sx + p. ``check`` uses the roots."""

PARAMS = {'s': 6, 'p': 1}
ANSWER = 34
VARIANTS = [{'s': 4}, {'p': 3}, {'s': 10, 'p': -2}]
TOL = 1e-9


def solve(s=6, p=1):
    return s * s - 2 * p


def check(s=6, p=1):
    import cmath
    d = cmath.sqrt(s * s - 4 * p)
    m, n = (s + d) / 2, (s - d) / 2
    v = (m * m + n * n).real
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
