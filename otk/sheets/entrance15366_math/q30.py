"""ข้อ 30 — f = x³ − 2x² − 2/x + 3, so the curve meets x = 2 at (2, 2).

``check`` adds the slope up from 1 to 2 in thin strips."""
PARAMS = {'m': 4, 'at': 2}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'m': 2}, {'at': 4}]


def solve(m=4, at=2):
    return at + (at ** 3 - 1) - m * (at ** 2 - 1) / 2 + 2 - 2 / at


def check(m=4, at=2):
    n = 20000
    h = (at - 1) / n
    return at + sum((3 * x * x - m * x + 2 / (x * x)) * h for x in (1 + (i + 0.5) * h for i in range(n)))
