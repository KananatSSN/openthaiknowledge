"""ข้อ 9 — (−1, 3) → (2, 3) → (2, −5).

``check`` steps to the mirror and the same way on; m is the −1 of the mirror line."""
PARAMS = {'m': -1}
ANSWER = (2, -5)
VARIANTS = [{'m': 1}]


def solve(m=-1):
    return (2, 2 * m - 3)


def check(m=-1):
    x, y, k = -1 + 3, 3, 0
    while y != m:
        y, k = y - 1, k + 1
    return (x, m - k)

