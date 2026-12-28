"""ข้อ 14 — The other factor is x² + mx − 3, and 4m = −8 gives m = −2, m² = 4.

−8x is ``n``x. ``check`` divides by x² + 4 for each m."""

PARAMS = {'n': -8}
ANSWER = 4
VARIANTS = [{'n': 12}, {'n': -20}, {'n': 4}]


def solve(n=-8):
    return (n // 4) ** 2


def check(n=-8):
    def remainder(m):
        row = [1, m, 1, n, -12]
        for i in range(3):
            row[i + 2] -= 4 * row[i]
        return row[3], row[4]

    return next(m * m for m in range(-20, 21) if remainder(m) == (0, 0))
