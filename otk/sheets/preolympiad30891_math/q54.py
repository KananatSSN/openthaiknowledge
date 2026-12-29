"""ข้อ 54 — One real solution means k² = 4·36·25 = 3600.

m²x² − kx + n² = 0. ``check`` matches (mx − n)²."""

PARAMS = {'m': 6, 'n': 5}
ANSWER = 3600
VARIANTS = [{'n': 2}, {'m': 3}, {'m': 7, 'n': 4}]


def solve(m=6, n=5):
    return 4 * m * m * n * n


def check(m=6, n=5):
    lo, hi = ((m * x - n) ** 2 for x in (-1, 1))
    k = (lo - hi) // 2                           # (mx − n)² = m²x² − kx + n²
    return k * k
