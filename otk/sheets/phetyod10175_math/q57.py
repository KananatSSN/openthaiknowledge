"""ข้อ 57 — B = ∫₀²(2x − x²)dx = 4/3 and A + B = 32/3, so A − B = 8.

``check`` adds strips for each region."""
PARAMS = {'m': 2}
ANSWER = 8
VARIANTS = [{'m': 1}]
TOL = 1e-4


def solve(m=2):
    return 4 ** 3 / 6 - 2 * (4 - m) ** 3 / 6


def check(m=2):
    n, A, B = 40000, 0, 0
    for i in range(n):
        x = 4 * (i + 0.5) / n
        curve = 4 * x - x * x
        A += min(curve, m * x)
        B += max(curve - m * x, 0)
    return (A - B) * 4 / n
