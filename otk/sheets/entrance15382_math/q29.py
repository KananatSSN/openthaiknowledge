"""ข้อ 29 — 6x + 1 = 7 at (1, 4), so 7x − y − 3 = 0.

``check`` looks for the constant that makes the line touch."""
PARAMS = {'m': 7}
ANSWER = -3
VARIANTS = [{'m': 13}, {'m': -5}]


def solve(m=7):
    x = (m - 1) / 6
    return 3 * x * x + x - m * x


def check(m=7):
    # 3x² + (1 − m)x − c = 0 has one root
    return next(c / 4 for c in range(-400, 401) if (1 - m) ** 2 + 12 * c / 4 == 0)
